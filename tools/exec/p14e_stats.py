"""Bar statistics for the phase-14E switch-on evaluation (D-281)."""

from __future__ import annotations

import itertools
import math
import random
import statistics
from collections.abc import Hashable, Sequence
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from feelies.forensics.exit_attribution import ArmEpisode, EpisodeDiff
from feelies.research.dsr import deflated_sharpe, standard_normal_cdf
from feelies.research.forward_ic import spearman_ic
from feelies.storage.reference.corporate_actions import exchange_timestamp_to_ny_date

_FPMIN = 1.0e-300
_BETA_EPS = 3.0e-14
_BETA_MAXIT = 200
_QUANTILE_TOL = 1.0e-12


def _betacf(a: float, b: float, x: float) -> float:
    """Lentz continued fraction for the incomplete-beta series."""
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < _FPMIN:
        d = _FPMIN
    d = 1.0 / d
    h = d
    for m in range(1, _BETA_MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < _FPMIN:
            d = _FPMIN
        c = 1.0 + aa / c
        if abs(c) < _FPMIN:
            c = _FPMIN
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < _FPMIN:
            d = _FPMIN
        c = 1.0 + aa / c
        if abs(c) < _FPMIN:
            c = _FPMIN
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < _BETA_EPS:
            return h
    raise ValueError("regularised incomplete beta did not converge")


def _regularized_incomplete_beta(x: float, a: float, b: float) -> float:
    if x < 0.0 or x > 1.0:
        raise ValueError(f"beta argument out of range: {x}")
    if x == 0.0 or x == 1.0:
        return x
    log_beta = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    front = math.exp(a * math.log(x) + b * math.log(1.0 - x) - log_beta)
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b


def t_cdf(x: float, df: float) -> float:
    """Student-t CDF from the regularised incomplete beta function."""
    if df <= 0.0:
        raise ValueError(f"t_cdf requires df > 0, got {df}")
    x = float(x)
    if x == 0.0:
        return 0.5
    z = df / (df + x * x)
    ib = _regularized_incomplete_beta(z, df / 2.0, 0.5)
    if x > 0.0:
        return 1.0 - 0.5 * ib
    return 0.5 * ib


def t_quantile(p: float, df: float) -> float:
    """Student-t quantile by bisection on ``t_cdf`` to 1e-12."""
    if not 0.0 < p < 1.0:
        raise ValueError(f"t_quantile requires p in (0, 1), got {p}")
    if df <= 0.0:
        raise ValueError(f"t_quantile requires df > 0, got {df}")
    lo = -1.0
    hi = 1.0
    while t_cdf(lo, df) > p:
        lo *= 2.0
    while t_cdf(hi, df) < p:
        hi *= 2.0
    while hi - lo > _QUANTILE_TOL:
        mid = (lo + hi) / 2.0
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


@dataclass(frozen=True)
class ClusterMean:
    """CR1 cluster mean and its Student-t interval."""

    mean: float
    se: float
    lo: float
    hi: float
    n: int
    clusters: int


def cluster_mean(
    values: Sequence[float],
    clusters: Sequence[Hashable],
    level: float = 0.95,
) -> ClusterMean:
    """Mean with a CR1 cluster-robust interval. ``G < 2`` raises ValueError."""
    if len(values) != len(clusters):
        raise ValueError("values and clusters must have the same length")
    n = len(values)
    if n == 0:
        raise ValueError("cluster_mean requires at least one observation")
    mean = statistics.fmean(values)
    sums: dict[Hashable, float] = {}
    for value, cluster in zip(values, clusters, strict=True):
        sums[cluster] = sums.get(cluster, 0.0) + (float(value) - mean)
    g = len(sums)
    if g < 2:
        raise ValueError(f"cluster_mean requires at least 2 clusters, got {g}")
    score = sum(total * total for total in sums.values())
    se = math.sqrt((g / (g - 1)) * score / n**2)
    half = t_quantile((1.0 + level) / 2.0, g - 1) * se
    return ClusterMean(
        mean=mean,
        se=se,
        lo=mean - half,
        hi=mean + half,
        n=n,
        clusters=g,
    )


def item1(
    values: Sequence[float],
    clusters: Sequence[Hashable],
    delta: float,
) -> tuple[ClusterMean, bool]:
    """Item 1: pass when the cluster interval's lower bound is above ``-delta``."""
    estimate = cluster_mean(values, clusters)
    return estimate, estimate.lo > -delta


def cvar(values: Sequence[float], alpha: float = 0.05) -> float:
    """Mean of the ``ceil(alpha * n)`` smallest values."""
    n = len(values)
    if n == 0:
        raise ValueError("cvar requires at least one observation")
    k = math.ceil(alpha * n)
    if k < 1:
        raise ValueError("cvar window is empty")
    return statistics.fmean(sorted(values)[:k])


def _groups(clusters: Sequence[Hashable]) -> tuple[list[Hashable], dict[Hashable, list[int]]]:
    order: list[Hashable] = []
    groups: dict[Hashable, list[int]] = {}
    for index, cluster in enumerate(clusters):
        if cluster not in groups:
            order.append(cluster)
            groups[cluster] = []
        groups[cluster].append(index)
    return order, groups


def item2(
    legacy: Sequence[float],
    engine: Sequence[float],
    clusters: Sequence[Hashable],
    draws: int = 10000,
    seed: int = 1400,
) -> tuple[float, float, float, bool]:
    """Item 2: paired day-block bootstrap of engine CVaR5 minus legacy CVaR5."""
    if not (len(legacy) == len(engine) == len(clusters)):
        raise ValueError("legacy, engine and clusters must have the same length")
    order, groups = _groups(clusters)
    g = len(order)
    if g < 1:
        raise ValueError("item2 requires at least one cluster")
    stat = cvar(engine) - cvar(legacy)
    rng = random.Random(seed)
    samples: list[float] = []
    for _ in range(draws):
        chosen = [order[rng.randrange(g)] for _ in range(g)]
        leg: list[float] = []
        eng: list[float] = []
        for cluster in chosen:
            for index in groups[cluster]:
                leg.append(legacy[index])
                eng.append(engine[index])
        samples.append(cvar(eng) - cvar(leg))
    ordered = sorted(samples)
    lo = ordered[int(0.025 * draws)]
    hi = ordered[int(0.975 * draws) - 1]
    return stat, lo, hi, lo > 0.0


def _population_moments(values: Sequence[float], mean: float) -> tuple[float, float]:
    n = len(values)
    m2 = sum((value - mean) ** 2 for value in values) / n
    m3 = sum((value - mean) ** 3 for value in values) / n
    m4 = sum((value - mean) ** 4 for value in values) / n
    return m3 / m2**1.5, m4 / m2**2


def item3(
    daily_diffs: Sequence[float],
    n_trials: int,
    in_sample_trial_variance: float,
) -> tuple[float, float, bool]:
    """Item 3: PSR of the daily paired-difference Sharpe. Pass at ``>= 0.95``."""
    n_obs = len(daily_diffs)
    mean = statistics.fmean(daily_diffs)
    observed = mean / statistics.stdev(daily_diffs)
    skewness, kurtosis = _population_moments(daily_diffs, mean)
    variance_used = max(1.0 / (n_obs - 1), in_sample_trial_variance)
    result = deflated_sharpe(
        observed_sharpe=observed,
        n_obs=n_obs,
        n_trials=n_trials,
        skewness=skewness,
        kurtosis=kurtosis,
        trial_sharpe_variance=variance_used,
    )
    psr = 1.0 - result.dsr_p_value
    return psr, variance_used, psr >= 0.95


def holm(pvalues: Sequence[float], alpha: float = 0.05) -> list[bool]:
    """Holm step-down. Reject while ``p_(k) <= alpha / (m - k + 1)``."""
    m = len(pvalues)
    rejected = [False] * m
    for rank, index in enumerate(sorted(range(m), key=lambda i: pvalues[i])):
        if pvalues[index] <= alpha / (m - rank):
            rejected[index] = True
            continue
        break
    return rejected


@dataclass(frozen=True)
class StratumRow:
    """One item-4 stratum, tested or only reported."""

    stratum: str
    n: int
    clusters: int
    estimate: ClusterMean | None
    t: float | None
    p_value: float | None
    tested: bool
    rejected: bool


def _one_sided_t(estimate: ClusterMean) -> tuple[float, float]:
    if estimate.se == 0.0:
        if estimate.mean < 0.0:
            return -math.inf, 0.0
        if estimate.mean > 0.0:
            return math.inf, 1.0
        return 0.0, 0.5
    t_stat = estimate.mean / estimate.se
    return t_stat, t_cdf(t_stat, estimate.clusters - 1)


def item4(
    values: Sequence[float],
    clusters: Sequence[Hashable],
    strata: Sequence[str],
    alpha: float = 0.05,
    min_pairs: int = 30,
    min_days: int = 5,
) -> tuple[list[StratumRow], bool]:
    """Item 4: one-sided cluster-t per stratum, Holm across tested strata."""
    if not (len(values) == len(clusters) == len(strata)):
        raise ValueError("values, clusters and strata must have the same length")
    order: list[str] = []
    indexes: dict[str, list[int]] = {}
    for index, label in enumerate(strata):
        if label not in indexes:
            order.append(label)
            indexes[label] = []
        indexes[label].append(index)
    prepared: list[tuple[str, int, int, ClusterMean | None, float | None, float | None, bool]] = []
    pvalues: list[float] = []
    for label in order:
        chosen = indexes[label]
        members = [values[index] for index in chosen]
        member_clusters = [clusters[index] for index in chosen]
        n = len(members)
        g = len(set(member_clusters))
        tested = n >= min_pairs and g >= min_days
        estimate: ClusterMean | None = None
        t_stat: float | None = None
        p_value: float | None = None
        if g >= 2:
            estimate = cluster_mean(members, member_clusters)
            t_stat, p_value = _one_sided_t(estimate)
        if tested and p_value is None:
            raise ValueError(f"stratum {label} is tested with fewer than 2 clusters")
        if tested:
            pvalues.append(p_value)
        prepared.append((label, n, g, estimate, t_stat, p_value, tested))
    decisions = holm(pvalues, alpha=alpha)
    decision = iter(decisions)
    rows: list[StratumRow] = []
    for label, n, g, estimate, t_stat, p_value, tested in prepared:
        rejected = next(decision) if tested else False
        rows.append(
            StratumRow(
                stratum=label,
                n=n,
                clusters=g,
                estimate=estimate,
                t=t_stat,
                p_value=p_value,
                tested=tested,
                rejected=rejected,
            )
        )
    return rows, not any(row.rejected for row in rows)


def tercile_cuts(values: Sequence[float]) -> list[float]:
    """Inclusive tercile cut points."""
    return statistics.quantiles(values, n=3, method="inclusive")


def vol_bucket(value: float, cuts: Sequence[float]) -> int:
    """1 at or below the first cut, 2 at or below the second, else 3."""
    c1, c2 = cuts
    if value <= c1:
        return 1
    if value <= c2:
        return 2
    return 3


def stratum_label(value: float, spread_ticks: int, cuts: Sequence[float]) -> str:
    """``vol<k>|tick1`` when the spread is 1 tick, else ``vol<k>|tick2+``."""
    tick = "tick1" if spread_ticks == 1 else "tick2+"
    return f"vol{vol_bucket(value, cuts)}|{tick}"


@dataclass(frozen=True)
class Pair:
    """One matched episode in bps of entry notional."""

    value_bps: float
    day: date
    symbol: str


def _arm_bps(arm: ArmEpisode | None) -> float:
    if arm is None:
        return 0.0
    notional = sum(
        (fill.fill_price * fill.filled_quantity for fill in arm.entry_fills),
        start=Decimal(0),
    )
    return float(arm.net_after_fees / notional * Decimal(10000))


def pairs(diffs: Sequence[EpisodeDiff]) -> list[Pair]:
    """Engine bps minus legacy bps. An absent arm is 0. UNEXPLAINED raises."""
    out: list[Pair] = []
    for diff in diffs:
        if diff.episode_class == "UNEXPLAINED":
            raise ValueError("UNEXPLAINED episode pair is a STOP")
        present = diff.engine if diff.engine is not None else diff.legacy
        if present is None:
            raise ValueError("episode pair has no arm")
        out.append(
            Pair(
                value_bps=_arm_bps(diff.engine) - _arm_bps(diff.legacy),
                day=exchange_timestamp_to_ny_date(present.entry_signal.timestamp_ns),
                symbol=present.symbol,
            )
        )
    return out


def delta_bps(half_spreads_bps: Sequence[float]) -> float:
    """``0.10`` times the median entry half-spread in bps."""
    return 0.10 * statistics.median(half_spreads_bps)


def power_gate(
    se_in: float,
    n_in: int,
    pairs_per_session: int,
    oos_sessions: int,
    delta: float,
) -> tuple[float, bool]:
    """Power of the item-1 gate on the expected out-of-sample sample. Pass at 0.80."""
    n_oos = pairs_per_session * oos_sessions
    se_oos = se_in * math.sqrt(n_in / n_oos)
    tcrit = t_quantile(0.975, oos_sessions - 1)
    power = standard_normal_cdf(delta / se_oos - tcrit)
    return power, power >= 0.80


def feasibility(
    entries: Sequence[tuple[float, float, date]],
    min_entries: int = 100,
) -> tuple[float, float, float, int, int, bool]:
    """Mean daily Spearman IC and its Student-t interval. Pass when lo > 0 and n >= 100."""
    by_day: dict[date, list[tuple[float, float]]] = {}
    order: list[date] = []
    for signal, forward, day in entries:
        if day not in by_day:
            order.append(day)
            by_day[day] = []
        by_day[day].append((float(signal), float(forward)))
    ics: list[float] = []
    for day in order:
        rows = by_day[day]
        if len(rows) < 3:
            continue
        ics.append(spearman_ic([row[0] for row in rows], [row[1] for row in rows]).rho)
    days_used = len(ics)
    if days_used < 2:
        raise ValueError(f"feasibility needs at least 2 days, got {days_used}")
    mean = statistics.fmean(ics)
    spread = statistics.stdev(ics)
    if spread == 0.0:
        lo = hi = mean
    else:
        se = spread / math.sqrt(days_used)
        tcrit = t_quantile(0.975, days_used - 1)
        lo = mean - tcrit * se
        hi = mean + tcrit * se
    n_entries = len(entries)
    return mean, lo, hi, days_used, n_entries, lo > 0.0 and n_entries >= min_entries


def cpcv_item1(
    values: Sequence[float],
    clusters: Sequence[Hashable],
    groups: int = 6,
    test_groups: int = 2,
) -> list[tuple[tuple[int, ...], ClusterMean]]:
    """Item-1 statistic on each embargoed contiguous-group test split."""
    if len(values) != len(clusters):
        raise ValueError("values and clusters must have the same length")
    days = sorted(set(clusters))
    count = len(days)
    buckets = [days[k * count // groups : (k + 1) * count // groups] for k in range(groups)]
    _, by_day = _groups(clusters)
    out: list[tuple[tuple[int, ...], ClusterMean]] = []
    for combo in itertools.combinations(range(groups), test_groups):
        chosen = set(combo)
        selected: list[Hashable] = []
        for k in combo:
            block = buckets[k]
            start = 1 if k > 0 and (k - 1) not in chosen else 0
            selected.extend(block[start:])
        sel_values: list[float] = []
        sel_clusters: list[Hashable] = []
        for day in selected:
            for index in by_day[day]:
                sel_values.append(values[index])
                sel_clusters.append(clusters[index])
        out.append((combo, cluster_mean(sel_values, sel_clusters)))
    return out
