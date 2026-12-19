"""Counter N (D-275, D-277): configuration identity, ledger CONFIG lines, register."""

from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import re
from pathlib import Path

from feelies.core.platform_config import PlatformConfig

RUN_KEYS = frozenset(
    {
        "symbols",
        "ssr_active_symbols",
        "moc_session_date",
        "rth_session_date",
        "early_close_dates",
        "market_holiday_dates",
        "session_open_ns",
        "event_calendar_path",
        "disk_cache_ingestion_health_rows",
        "ingest_terminal_symbol_health",
    }
)
CHOICE_KEYS = frozenset(
    {
        "cost_stress_multiplier",
        "backtest_fill_latency_ns",
        "market_data_latency_ns",
        "sensor_specs",
    }
)
ORACLE_CONFIG = Path("configs/bt_position_arbitrary_not_calibrated.yaml")
LEDGER = Path("docs/architecture/target/out/exec/LEDGER_14E.md")
REGISTER = Path("docs/architecture/target/out/exec/P-14E_config_register.csv")

ConfigLine = tuple[str, str, str, str, str]
Row = tuple[str, str, str, str, str]

_CONFIG = re.compile(r"^  CONFIG:\s+([0-9a-f]{64}) (\S+) (\S+) (\S+)$")
_HEADING = re.compile(r"^## (T-\d+[a-z]?)\b")


def identity(config: PlatformConfig) -> str:
    """Computed on the configuration as loaded (YAML plus declared 14E overrides),
    before any harness or bootstrap step (D-278)."""
    snapshot = config.snapshot(ts_ns=0).data
    for spec in snapshot["alpha_specs"]:
        if spec["sha256"] == "":
            raise ValueError(f"alpha spec {spec['name']} has an empty manifest hash")
    data = {k: v for k, v in snapshot.items() if k not in RUN_KEYS}
    raw = json.dumps(data, sort_keys=True, default=str)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def load_config(path: Path, root: Path | None = None) -> PlatformConfig:
    base = Path(__file__).resolve().parents[2] if root is None else root
    config = PlatformConfig.from_yaml(path)
    specs = [spec if spec.is_absolute() else base / spec for spec in config.alpha_specs]
    return dataclasses.replace(config, alpha_specs=specs)


def oracle_identity(root: Path) -> str:
    return identity(load_config(root / ORACLE_CONFIG, root))


def parse_config_lines(text: str) -> list[ConfigLine]:
    """(identity, alpha_id, arm, sample, rung) for each CONFIG line, in order."""
    found: list[ConfigLine] = []
    rung: str | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        heading = _HEADING.match(line)
        if heading is not None:
            rung = heading.group(1)
            continue
        if not line.startswith("  CONFIG:"):
            continue
        match = _CONFIG.match(line)
        if match is None or rung is None:
            raise ValueError(f"line {number}: malformed CONFIG line: {line!r}")
        ident, alpha_id, arm, sample = match.groups()
        found.append((ident, alpha_id, arm, sample, rung))
    return found


def register_rows(root: Path) -> list[Row]:
    """(identity, first_rung, alpha_id, arm, sample); the oracle row first."""
    rows: list[Row] = [
        (oracle_identity(root), "N0", "sig_position_fixture_v1", "engine", "pre-14E")
    ]
    seen = {rows[0][0]}
    text = (root / LEDGER).read_text(encoding="utf-8")
    for ident, alpha_id, arm, sample, rung in parse_config_lines(text):
        if ident in seen:
            continue
        seen.add(ident)
        rows.append((ident, rung, alpha_id, arm, sample))
    return rows


def render_register(rows: list[Row]) -> str:
    lines = ["identity,first_rung,alpha_id,arm,sample"]
    lines.extend(",".join(row) for row in rows)
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the register csv")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    rows = register_rows(root)
    print(f"N={len(rows)}")
    print(f"ORACLE={rows[0][0]}")
    if args.write:
        data = render_register(rows).encode("utf-8")
        (root / REGISTER).write_bytes(data)
        print(f"SHA256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
