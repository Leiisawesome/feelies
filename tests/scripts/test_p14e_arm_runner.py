"""Fail-first checks for the 14E arm runner (D-274, D-280)."""

from __future__ import annotations

import copy
import importlib.util
import json
import os
import sys
from decimal import Decimal
from pathlib import Path

import pytest
import yaml

from feelies.core.events import NBBOQuote, OrderRequest, OrderType, Side
from feelies.execution._fill_helpers import STOP_EXIT_REASONS
from feelies.storage.cache_replay import CacheReplayError, load_event_log_from_disk_cache
from feelies.storage.disk_event_cache import DiskEventCache
from tools.exec.config_counter import load_config, parse_config_lines

_REPO = Path(__file__).resolve().parents[2]
_SCRIPT = _REPO / "scripts" / "p14e_arm_runner.py"
_REGISTER = _REPO / "docs/architecture/target/out/exec/P-14E_config_register.csv"
_ORACLE_CONFIG = _REPO / "configs/bt_position_arbitrary_not_calibrated.yaml"
_SHORTS = ("benign_midcap", "kyle_drift", "inventory_revert", "hawkes_burst")
_EXIT_POLICY = {
    "adverse": {"form": "fixed", "ticks": 3},
    "favorable": {"form": "fixed", "ticks": 2},
    "horizon": {"seconds": 120},
}


def _load_mod():
    spec = importlib.util.spec_from_file_location("p14e_arm_runner", _SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["p14e_arm_runner"] = mod
    spec.loader.exec_module(mod)
    return mod


def _order(sequence: int, order_type: OrderType, reason: str = "") -> OrderRequest:
    return OrderRequest(
        timestamp_ns=sequence,
        correlation_id=f"o{sequence}",
        sequence=sequence,
        order_id=f"order-{sequence}",
        symbol="APP",
        side=Side.BUY,
        order_type=order_type,
        quantity=100,
        reason=reason,
    )


def _oracle_identity() -> str:
    lines = _REGISTER.read_text(encoding="utf-8").splitlines()
    return lines[1].split(",")[0]


def test_legacy_configs_differ_in_routing_only() -> None:
    for short in _SHORTS:
        shipped = load_config(_REPO / f"configs/bt_sig_{short}.yaml").snapshot(ts_ns=0).data
        legacy = load_config(_REPO / f"configs/bt_14e_legacy_{short}.yaml").snapshot(ts_ns=0).data
        keys = set(shipped) | set(legacy)
        differ = {k for k in keys if shipped.get(k) != legacy.get(k)}
        assert differ == {
            "execution_mode",
            "position_manager_urgency_exec",
            "session_flatten_seconds_before_close",
        }, short
        assert legacy["execution_mode"] == "market", short
        assert legacy["position_manager_urgency_exec"] is False, short
        assert legacy["session_flatten_seconds_before_close"] == 60, short


def test_engine_spec_transform() -> None:
    mod = _load_mod()
    dropped = {"hazard_exit", "safety_exit_policy"}
    for short in _SHORTS:
        path = _REPO / f"alphas/sig_{short}_v1/sig_{short}_v1.alpha.yaml"
        shipped = yaml.safe_load(path.read_text(encoding="utf-8"))
        before = copy.deepcopy(shipped)
        spec = mod.engine_spec(shipped, _EXIT_POLICY)
        assert shipped == before, short
        assert not dropped & set(spec), short
        assert spec["exit_policy"] == _EXIT_POLICY, short
        rest = {k: v for k, v in spec.items() if k != "exit_policy"}
        assert rest == {k: v for k, v in shipped.items() if k not in dropped}, short


def test_engine_platform_overrides_zero_l6() -> None:
    mod = _load_mod()
    assert mod.ENGINE_PLATFORM_OVERRIDES == {
        "stop_loss_pct": 0,
        "stop_loss_per_share": 0,
        "trail_activate_pct": 0,
        "trail_activate_per_share": 0,
    }


def test_refuses_non_market_order() -> None:
    mod = _load_mod()
    mixed = (_order(1, OrderType.MARKET), _order(2, OrderType.LIMIT))
    assert mod.order_type_verdict(mixed)
    market = (_order(1, OrderType.MARKET), _order(2, OrderType.MARKET, "STOP_EXIT"))
    assert mod.order_type_verdict(market) == []


def test_reason_classes() -> None:
    mod = _load_mod()
    for reason in STOP_EXIT_REASONS:
        assert mod.reason_class(reason) == "surcharge", reason
    assert mod.NO_SURCHARGE_REASONS == frozenset(
        {"", "SESSION_FLAT", "FAVORABLE_EXCURSION", "HORIZON", "INVALIDATION"}
    )
    for reason in mod.NO_SURCHARGE_REASONS:
        assert mod.reason_class(reason) == "no-surcharge", reason
    orders = (
        _order(1, OrderType.MARKET, "FORCE_FLATTEN"),
        _order(2, OrderType.MARKET, "FORCE_FLATTEN"),
        _order(3, OrderType.MARKET, "STOP_EXIT"),
        _order(4, OrderType.MARKET),
    )
    counts = mod.order_counts(orders)
    assert counts["force_flatten_count"] == 2
    assert counts["reason_classes"]["surcharge"] == {"FORCE_FLATTEN": 2, "STOP_EXIT": 1}
    assert mod.reason_verdict(orders) == []


def test_refuses_unlisted_reason() -> None:
    mod = _load_mod()
    for reason in ("WORKING_EXIT_FALLBACK", "SESSION_FLATTEN"):
        assert mod.reason_class(reason) is None, reason
        assert mod.reason_verdict((_order(1, OrderType.MARKET, reason),)), reason


def test_config_line_round_trip() -> None:
    mod = _load_mod()
    ident = "0123456789abcdef" * 4
    line = mod.config_line(ident, "sig_kyle_drift_v1", "legacy", "in-sample")
    text = f"## T-99 x\n{line}\n"
    assert parse_config_lines(text) == [
        (ident, "sig_kyle_drift_v1", "legacy", "in-sample", "T-99"),
    ]


def test_oracle_real_path(tmp_path: Path) -> None:
    mod = _load_mod()
    try:
        load_event_log_from_disk_cache(["APP"], "2026-03-26", "2026-03-26")
    except CacheReplayError as exc:
        if os.environ.get("FEELIES_REQUIRE_BASELINE_CACHE", "").strip().lower() in {
            "1",
            "true",
            "yes",
        }:
            pytest.fail(f"FEELIES_REQUIRE_BASELINE_CACHE is set; cache miss: {exc}")
        pytest.skip(f"APP 2026-03-26 disk cache missing ({exc})")
    out = tmp_path / "run"
    argv = [
        "--config",
        str(_ORACLE_CONFIG),
        "--alpha-id",
        "sig_position_fixture_v1",
        "--arm",
        "engine",
        "--symbol",
        "APP",
        "--start",
        "2026-03-26",
        "--end",
        "2026-03-26",
        "--sample",
        "pre-14E",
        "--out",
        str(out),
    ]
    assert mod.main(argv) == 3
    result = json.loads((out / "result.json").read_text(encoding="utf-8"))
    assert result["status"] == "STOP"
    assert any(r.startswith("non-MARKET") for r in result["stop_reasons"])
    line = (out / "config_line.txt").read_text(encoding="utf-8").strip("\n")
    assert line.split()[1] == _oracle_identity()


def _kyle_argv(out: Path, start: str, end: str, sample: str, symbol: str = "APP") -> list[str]:
    return [
        "--config",
        str(_REPO / "configs/bt_14e_legacy_kyle_drift.yaml"),
        "--alpha-id",
        "sig_kyle_drift_v1",
        "--arm",
        "legacy",
        "--symbol",
        symbol,
        "--start",
        start,
        "--end",
        end,
        "--sample",
        sample,
        "--out",
        str(out),
    ]


def test_refuses_bad_day(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    mod = _load_mod()

    def refuse(*args: object, **kwargs: object) -> None:
        raise AssertionError("the cache was read")

    monkeypatch.setattr(mod, "load_event_log_from_disk_cache", refuse)
    cases = (
        ("2026-03-02", "2026-03-03", "in-sample"),
        ("2025-12-24", "2025-12-24", "in-sample"),
        ("2026-07-23", "2026-07-23", "in-sample"),
        ("2026-07-30", "2026-07-30", "out-of-sample"),
    )
    for k, (start, end, sample) in enumerate(cases):
        assert mod.main(_kyle_argv(tmp_path / f"run{k}", start, end, sample)) == 2, start


def test_refuses_unhealthy_day(tmp_path: Path) -> None:
    mod = _load_mod()
    quote = NBBOQuote(
        timestamp_ns=1,
        correlation_id="q",
        sequence=1,
        symbol="SYN",
        bid=Decimal("100.00"),
        ask=Decimal("100.02"),
        bid_size=1000,
        ask_size=1000,
        exchange_timestamp_ns=1,
    )
    cache = tmp_path / "cache"
    DiskEventCache(cache).save("SYN", "2026-01-07", [quote], ingestion_health="DEGRADED")
    argv = _kyle_argv(tmp_path / "run", "2026-01-07", "2026-01-07", "in-sample", "SYN")
    assert mod.main([*argv, "--cache-dir", str(cache)]) == 2
