"""Constructed-data checks for the phase-14E bar statistics (D-281)."""

from __future__ import annotations

import math
import statistics
from datetime import date, timedelta
from decimal import Decimal

import pytest

from feelies.core.events import Signal, SignalDirection
from feelies.forensics.exit_attribution import ArmEpisode, EpisodeDiff, Fill
from feelies.research.dsr import probabilistic_sharpe_ratio
from feelies.storage.reference.corporate_actions import exchange_timestamp_to_ny_date


def _load():
    import tools.exec.p14e_stats as stats

    return stats


def _episode(
    net: str,
    fills: tuple[tuple[str, int], ...],
    symbol: str,
    timestamp_ns: int,
) -> ArmEpisode:
    signal = Signal(
        timestamp_ns=timestamp_ns,
        correlation_id="c",
        sequence=1,
        symbol=symbol,
        strategy_id="alpha",
        direction=SignalDirection.LONG,
        strength=1.0,
        edge_estimate_bps=1.0,
    )
    entry = tuple(
        Fill(
            fill_price=Decimal(price),
            filled_quantity=qty,
            timestamp_ns=timestamp_ns,
            fees=Decimal("0"),
            sequence=index,
        )
        for index, (price, qty) in enumerate(fills, start=1)
    )
    return ArmEpisode(
        symbol=symbol,
        strategy_id="alpha",
        entry_signal=signal,
        side="LONG",
        entry_fills=entry,
        exit_fills=(),
        net_after_fees=Decimal(net),
        holding_time_ns=1,
    )


def _diff(kind: str, legacy: ArmEpisode | None, engine: ArmEpisode | None) -> EpisodeDiff:
    return EpisodeDiff(
        episode_class=kind,
        engine_reason="",
        legacy_reason="",
        explanation="",
        legacy=legacy,
        engine=engine,
        legacy_mae=None,
        engine_mae=None,
        engine_worst=None,
    )


def test_t_quantile_table() -> None:
    stats = _load()
    expected = (
        (1, 12.706204736174698),
        (10, 2.2281388519649385),
        (30, 2.0422724563012373),
        (60, 2.0002978220142604),
    )
    for df, want in expected:
        assert stats.t_quantile(0.975, df) == pytest.approx(want, abs=1e-6)


def test_cluster_mean_hand() -> None:
    stats = _load()
    estimate = stats.cluster_mean([1, 2, 3, 4], ["a", "a", "b", "b"])
    assert estimate.mean == 2.5
    assert estimate.se == 1.0
    assert estimate.clusters == 2
    assert estimate.lo == pytest.approx(2.5 - 12.706204736174698, abs=1e-6)


def test_cluster_mean_singletons() -> None:
    stats = _load()
    values = [1.0, 3.0, 5.0, 9.0]
    estimate = stats.cluster_mean(values, ["a", "b", "c", "d"])
    assert estimate.se == pytest.approx(statistics.stdev(values) / math.sqrt(len(values)))


def test_item1_boundary() -> None:
    stats = _load()
    values = [1, 2, 3, 4]
    clusters = ["a", "a", "b", "b"]
    lo = 2.5 - 12.706204736174698
    passed = stats.item1(values, clusters, -lo + 1e-4)
    failed = stats.item1(values, clusters, -lo - 1e-4)
    assert passed[1] is True
    assert failed[1] is False


def test_cvar() -> None:
    stats = _load()
    assert stats.cvar(list(range(1, 21))) == 1.0
    assert stats.cvar(list(range(1, 41))) == 1.5


def test_item2_bootstrap() -> None:
    stats = _load()
    legacy = [1.0, 2.0, 3.0, 4.0]
    clusters = ["a", "a", "b", "b"]
    shifted = stats.item2(legacy, [value + 10.0 for value in legacy], clusters)
    assert shifted == stats.item2(legacy, [value + 10.0 for value in legacy], clusters)
    assert shifted[3] is True
    flat = stats.item2(legacy, list(legacy), clusters)
    assert flat[0] == 0.0
    assert flat[3] is False


def test_item3_floor() -> None:
    stats = _load()
    diffs = [1.0, 2.0, 3.0, 4.0, 5.0]
    n_obs = len(diffs)
    floor = 1.0 / (n_obs - 1)
    below, used_below, _ = stats.item3(diffs, 1, floor / 2.0)
    assert used_below == floor
    _above, used_above, _ = stats.item3(diffs, 1, floor * 2.0)
    assert used_above == floor * 2.0
    mean = statistics.fmean(diffs)
    sharpe = mean / statistics.pstdev(diffs)
    m2 = sum((value - mean) ** 2 for value in diffs) / n_obs
    m3 = sum((value - mean) ** 3 for value in diffs) / n_obs
    m4 = sum((value - mean) ** 4 for value in diffs) / n_obs
    expected = probabilistic_sharpe_ratio(
        observed_sharpe=sharpe,
        threshold_sharpe=0.0,
        n_obs=n_obs,
        skewness=m3 / m2**1.5,
        kurtosis=m4 / m2**2,
    )
    assert below == pytest.approx(expected, rel=1e-12)


def test_item3_population_scale() -> None:
    stats = _load()
    diffs = [1.0, 2.0, 4.0, 7.0, 11.0, 3.0]
    n_obs = len(diffs)
    psr, _used, _passed = stats.item3(diffs, 1, 0.5 / (n_obs - 1))
    mean = statistics.fmean(diffs)
    sharpe = mean / statistics.pstdev(diffs)
    m2 = sum((value - mean) ** 2 for value in diffs) / n_obs
    m3 = sum((value - mean) ** 3 for value in diffs) / n_obs
    m4 = sum((value - mean) ** 4 for value in diffs) / n_obs
    skewness = m3 / m2**1.5
    kurtosis = m4 / m2**2
    expected = probabilistic_sharpe_ratio(
        observed_sharpe=sharpe,
        threshold_sharpe=0.0,
        n_obs=n_obs,
        skewness=skewness,
        kurtosis=kurtosis,
    )
    assert psr == pytest.approx(expected, rel=1e-12)
    sample = probabilistic_sharpe_ratio(
        observed_sharpe=mean / statistics.stdev(diffs),
        threshold_sharpe=0.0,
        n_obs=n_obs,
        skewness=skewness,
        kurtosis=kurtosis,
    )
    assert abs(sample - expected) > 1e-9


def test_item3_flat_series() -> None:
    stats = _load()
    psr, variance_used, passed = stats.item3([2.0] * 5, 1, 0.0)
    assert math.isnan(psr) is True
    assert passed is False
    assert variance_used == 1 / (5 - 1)


def test_item4_holm() -> None:
    stats = _load()
    assert stats.holm([0.01, 0.04, 0.03]) == [True, False, False]
    values: list[float] = []
    clusters: list[str] = []
    strata: list[str] = []
    for index in range(29):
        values.append(-1.0 - index)
        clusters.append(f"s{index % 6}")
        strata.append("small")
    for day in range(5):
        for index in range(6):
            values.append(-10.0 - day - 0.1 * index)
            clusters.append(f"n{day}")
            strata.append("neg")
    rows, passed = stats.item4(values, clusters, strata)
    small = next(row for row in rows if row.stratum == "small")
    negative = next(row for row in rows if row.stratum == "neg")
    assert small.n == 29
    assert small.tested is False
    assert negative.tested is True
    assert negative.rejected is True
    assert passed is False


def test_strata() -> None:
    stats = _load()
    cuts = stats.tercile_cuts(list(range(1, 10)))
    assert cuts == [11 / 3, 19 / 3]
    points = (
        (11 / 3, 1, "vol1|tick1"),
        (11 / 3, 2, "vol1|tick2+"),
        (19 / 3, 1, "vol2|tick1"),
        (19 / 3, 2, "vol2|tick2+"),
        (19 / 3 + 1, 1, "vol3|tick1"),
        (19 / 3 + 1, 2, "vol3|tick2+"),
    )
    for value, spread, label in points:
        assert stats.stratum_label(value, spread, cuts) == label


def test_pairs() -> None:
    stats = _load()
    timestamp_ns = 1_700_000_000_000_000_000
    legacy = _episode("23", (("2", 100), ("3", 10)), "APP", timestamp_ns)
    engine = _episode("10", (("4", 50),), "APP", timestamp_ns)
    day = exchange_timestamp_to_ny_date(timestamp_ns)
    # legacy notional 230, bps 1000; engine notional 200, bps 500.
    for kind in ("SAME", "EXIT_CHANGED"):
        got = stats.pairs([_diff(kind, legacy, engine)])
        assert got[0].value_bps == -500.0
        assert got[0].day == day
        assert got[0].symbol == "APP"
    legacy_only = stats.pairs([_diff("LEGACY_ONLY", legacy, None)])
    assert legacy_only[0].value_bps == -1000.0
    engine_only = stats.pairs([_diff("ENGINE_ONLY", None, engine)])
    assert engine_only[0].value_bps == 500.0
    with pytest.raises(ValueError):
        stats.pairs([_diff("UNEXPLAINED", legacy, engine)])


def test_delta_rule() -> None:
    stats = _load()
    assert stats.delta_bps([10, 20, 30, 40]) == 2.5


def test_power_formula() -> None:
    stats = _load()
    power, passed = stats.power_gate(1, 100, 2, 50, 5)
    expected = statistics.NormalDist().cdf(5 - 2.0095752344892093)
    assert power == pytest.approx(expected, abs=1e-6)
    assert passed is True


def test_feasibility() -> None:
    stats = _load()
    full: list[tuple[float, float, date]] = []
    for offset in range(4):
        day = date(2026, 1, offset + 1)
        for index in range(30):
            full.append((float(index), float(index), day))
    mean, lo, _hi, days_used, n_entries, passed = stats.feasibility(full)
    assert days_used == 4
    assert n_entries == 120
    assert mean == 1.0
    assert lo == 1.0
    assert passed is True
    short: list[tuple[float, float, date]] = []
    for offset, count in enumerate((24, 25, 25, 25)):
        day = date(2026, 2, offset + 1)
        for index in range(count):
            short.append((float(index), float(index), day))
    assert len(short) == 99
    assert stats.feasibility(short)[5] is False
    one_day = [(float(index), float(index), date(2026, 3, 1)) for index in range(30)]
    with pytest.raises(ValueError):
        stats.feasibility(one_day)


def test_cpcv_splits() -> None:
    stats = _load()
    origin = date(2026, 3, 2)
    days = [origin + timedelta(days=index) for index in range(12)]
    splits = stats.cpcv_item1([float(index) for index in range(12)], days)
    assert len(splits) == 15
    by_combo = {combo: estimate for combo, estimate in splits}
    embargoed = by_combo[(1, 3)]
    assert embargoed.n == 2
    assert embargoed.clusters == 2
    assert embargoed.mean == 5.0
    adjacent = by_combo[(0, 1)]
    assert adjacent.n == 4
    assert adjacent.clusters == 4
    assert adjacent.mean == 1.5
