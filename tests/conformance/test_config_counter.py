"""Counter N (D-275, D-277): configuration identity, the N0 seed, the register."""

from __future__ import annotations

import ast
import dataclasses
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import pytest

from tools.exec.config_counter import (
    CHOICE_KEYS,
    ORACLE_CONFIG,
    RUN_KEYS,
    identity,
    load_config,
    oracle_identity,
    parse_config_lines,
    register_rows,
    render_register,
)

_ROOT = Path(__file__).resolve().parents[2]
_PLAN = _ROOT / "docs/architecture/target/out/phase14e_calibration.md"
_REGISTER = _ROOT / "docs/architecture/target/out/exec/P-14E_config_register.csv"
_FIXTURE = _ROOT / "tests/position_engine/fixtures/sig_position_fixture_v1.alpha.yaml"


def test_identity_ignores_run_keys() -> None:
    config = load_config(_ROOT / ORACLE_CONFIG)
    others: dict[str, Any] = {
        "symbols": frozenset({"ZZZZ"}),
        "ssr_active_symbols": ("ZZZZ",),
        "moc_session_date": "2001-01-02",
        "rth_session_date": "2001-01-02",
        "early_close_dates": ("2001-01-02",),
        "market_holiday_dates": ("2001-01-01",),
        "session_open_ns": 1,
        "event_calendar_path": Path("other_calendar.json"),
        "disk_cache_ingestion_health_rows": (("ZZZZ", "2001-01-02", "HEALTHY"),),
        "ingest_terminal_symbol_health": (("ZZZZ", "HEALTHY"),),
    }
    assert set(others) == RUN_KEYS
    base = identity(config)
    for name, value in others.items():
        changed = dataclasses.replace(config, **{name: value})
        assert changed.snapshot(ts_ns=0).checksum != config.snapshot(ts_ns=0).checksum, name
        assert identity(changed) == base, name


def test_identity_tracks_choices(tmp_path: Path) -> None:
    config = load_config(_ROOT / ORACLE_CONFIG)
    base = identity(config)
    modes = ("market", "passive_limit", "minimum_cost")
    choices: dict[str, Any] = {
        "execution_mode": next(m for m in modes if m != config.execution_mode),
        "position_manager_urgency_exec": not config.position_manager_urgency_exec,
        "stop_loss_pct": config.stop_loss_pct + 1.0,
        "parameter_overrides": {
            **config.parameter_overrides,
            "zz_config_counter_probe": {"x": 1},
        },
    }
    for name, value in choices.items():
        assert identity(dataclasses.replace(config, **{name: value})) != base, name

    data = _FIXTURE.read_bytes()
    edited = data.replace(b"measurement instrument", b"measurement Instrument", 1)
    assert edited != data
    copy_a = tmp_path / "a" / _FIXTURE.name
    copy_b = tmp_path / "b" / _FIXTURE.name
    copy_a.parent.mkdir()
    copy_b.parent.mkdir()
    copy_a.write_bytes(data)
    copy_b.write_bytes(edited)
    alpha_a = dataclasses.replace(config, alpha_specs=[copy_a])
    alpha_b = dataclasses.replace(config, alpha_specs=[copy_b])
    assert identity(alpha_a) != identity(alpha_b)


def test_identity_definition() -> None:
    config = load_config(_ROOT / ORACLE_CONFIG)
    data = {k: v for k, v in config.snapshot(ts_ns=0).data.items() if k not in RUN_KEYS}
    raw = json.dumps(data, sort_keys=True, default=str)
    assert identity(config) == hashlib.sha256(raw.encode("utf-8")).hexdigest()


def test_parse_config_lines() -> None:
    one = "a" * 64
    two = "0123456789abcdef" * 4
    text = (
        "## T-30 First rung\n"
        "\n"
        f"  CONFIG:        {one} alpha_x engine in-sample\n"
        f"  CONFIG:        {two} alpha_y baseline in-sample\n"
        "## T-31 Second rung\n"
        f"  CONFIG:        {one} alpha_x engine holdout\n"
    )
    assert parse_config_lines(text) == [
        (one, "alpha_x", "engine", "in-sample", "T-30"),
        (two, "alpha_y", "baseline", "in-sample", "T-30"),
        (one, "alpha_x", "engine", "holdout", "T-31"),
    ]
    with pytest.raises(ValueError):
        parse_config_lines("## T-30 First rung\n  CONFIG:        notahash alpha_x engine s\n")


def test_lettered_heading_files_config_line() -> None:
    ident = "b" * 64
    text = f"## T-23 a\n## T-25b b\n  CONFIG:        {ident} alpha_x legacy in-sample\n"
    assert parse_config_lines(text) == [(ident, "alpha_x", "legacy", "in-sample", "T-25b")]


def test_oracle_seeds_register() -> None:
    first = register_rows(_ROOT)[0]
    assert first == (
        oracle_identity(_ROOT),
        "N0",
        "sig_position_fixture_v1",
        "engine",
        "pre-14E",
    )


def test_committed_ledger_n() -> None:
    assert len(register_rows(_ROOT)) == 1


def test_plan_counter_line() -> None:
    text = _PLAN.read_text(encoding="utf-8")
    found = re.findall(r"^Counter N: (\d+) \(", text, re.MULTILINE)
    assert len(found) == 1
    assert int(found[0]) == len(register_rows(_ROOT))


def test_committed_register_matches() -> None:
    expected = render_register(register_rows(_ROOT)).encode("utf-8")
    assert _REGISTER.read_bytes() == expected


def test_run_keys_cover_config_replacements() -> None:
    names: set[str] = set()
    for path in sorted((_ROOT / "src/feelies").rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not node.args:
                continue
            func = node.func
            if isinstance(func, ast.Name):
                is_replace = func.id in {"replace", "_cfg_replace"}
            elif isinstance(func, ast.Attribute):
                is_replace = (
                    func.attr == "replace"
                    and isinstance(func.value, ast.Name)
                    and func.value.id in {"dataclasses", "_dc"}
                )
            else:
                is_replace = False
            first = node.args[0]
            if (
                is_replace
                and isinstance(first, ast.Name)
                and first.id in {"config", "cfg", "platform_config"}
            ):
                names.update(k.arg for k in node.keywords if k.arg is not None)
    assert not RUN_KEYS & CHOICE_KEYS
    assert names <= RUN_KEYS | CHOICE_KEYS, sorted(names - (RUN_KEYS | CHOICE_KEYS))
    assert names == {
        "symbols",
        "rth_session_date",
        "moc_session_date",
        "event_calendar_path",
        "session_open_ns",
        "disk_cache_ingestion_health_rows",
        "ingest_terminal_symbol_health",
        "cost_stress_multiplier",
        "backtest_fill_latency_ns",
        "market_data_latency_ns",
        "sensor_specs",
    }


def test_identity_refuses_empty_spec_hash(tmp_path: Path) -> None:
    config = load_config(_ROOT / ORACLE_CONFIG)
    missing = dataclasses.replace(config, alpha_specs=[tmp_path / "missing.alpha.yaml"])
    with pytest.raises(ValueError):
        identity(missing)


def test_load_config_resolves_from_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    config = load_config(_ROOT / ORACLE_CONFIG)
    oracle = _REGISTER.read_text(encoding="utf-8").splitlines()[1].split(",")[0]
    assert identity(config) == oracle
