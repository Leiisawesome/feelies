"""Previous-day fetch on a constructed cache with a fake ingest (D-302)."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable, Collection, Mapping
from decimal import Decimal
from pathlib import Path

import pytest

from feelies.core.events import NBBOQuote
from feelies.storage.disk_event_cache import DiskEventCache

_PAIRS = [("APP", "2026-03-03"), ("CROX", "2026-03-03")]


def _load():
    import tools.exec.p14e_fetch as fetch

    return fetch


def _quote(symbol: str) -> NBBOQuote:
    return NBBOQuote(
        timestamp_ns=1_000,
        correlation_id="q1",
        sequence=1,
        symbol=symbol,
        bid=Decimal("10.01"),
        ask=Decimal("10.03"),
        bid_size=100,
        ask_size=200,
        exchange_timestamp_ns=900,
    )


def _save(cache: Path, symbol: str, day: str, health: str = "HEALTHY", events: int = 2) -> None:
    DiskEventCache(cache).save(symbol, day, [_quote(symbol)] * events, ingestion_health=health)


def _cache(root: Path) -> Path:
    cache = root / "cache"
    _save(cache, "APP", "2026-03-04")
    _save(cache, "CROX", "2026-03-04")
    return cache


def _fake(
    calls: list[tuple[str, str]],
    health: Mapping[tuple[str, str], str] | None = None,
    empty: Collection[tuple[str, str]] = (),
    fail: Collection[tuple[str, str]] = (),
) -> Callable[[str, str, Path], None]:
    def ingest(symbol: str, day: str, cache_dir: Path) -> None:
        calls.append((symbol, day))
        if (symbol, day) in fail:
            raise RuntimeError(f"no tape for {symbol} {day}")
        events = 0 if (symbol, day) in empty else 2
        _save(cache_dir, symbol, day, (health or {}).get((symbol, day), "HEALTHY"), events)

    return ingest


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_fetch_list_by_rule(tmp_path: Path) -> None:
    fetch = _load()
    cache = tmp_path / "cache"
    for symbol, day in (
        ("APP", "2026-03-04"),
        ("APP", "2026-03-05"),
        ("APP", "2025-12-01"),
        ("APP", "2025-12-26"),
        ("CROX", "2026-03-09"),
    ):
        _save(cache, symbol, day)
    assert fetch.fetch_list(cache) == [("APP", "2026-03-03"), ("CROX", "2026-03-06")]


def test_refuses_before_any_call(tmp_path: Path) -> None:
    fetch = _load()
    cache = _cache(tmp_path)
    calls: list[tuple[str, str]] = []
    ingest = _fake(calls)
    evidence = tmp_path / "evidence"
    with pytest.raises(ValueError, match="expected 3"):
        fetch.fetch(cache, _PAIRS, 3, ingest, evidence)
    with pytest.raises(ValueError, match="already cached"):
        fetch.fetch(cache, [_PAIRS[0], ("APP", "2026-03-04")], 2, ingest, evidence)
    with pytest.raises(ValueError, match="embargo"):
        fetch.fetch(cache, [_PAIRS[0], ("APP", "2026-07-23")], 2, ingest, evidence)
    assert calls == []
    assert not evidence.exists()


def test_fetch_writes_only_listed(tmp_path: Path) -> None:
    fetch = _load()
    cache = _cache(tmp_path)
    before = fetch.snapshot(cache)
    calls: list[tuple[str, str]] = []
    report = fetch.fetch(cache, _PAIRS, 2, _fake(calls), tmp_path / "evidence")
    assert calls == _PAIRS
    assert report["status"] == "CLEAN"
    assert report["existing_unchanged"] is True
    assert report["new_files_exact"] is True
    after = fetch.snapshot(cache)
    assert {name: after[name] for name in before} == before
    names = sorted(
        f"{symbol}/{day}{suffix}"
        for symbol, day in _PAIRS
        for suffix in (".jsonl.gz", ".manifest.json")
    )
    lines = (tmp_path / "evidence" / "created.csv").read_text(encoding="utf-8").splitlines()
    assert lines == ["path,sha256", *(f"{name},{_sha(cache / name)}" for name in names)]


def test_unhealthy_day_stops(tmp_path: Path) -> None:
    fetch = _load()
    cache = _cache(tmp_path)
    ingest = _fake([], health={_PAIRS[0]: "DEGRADED"}, empty={_PAIRS[1]})
    report = fetch.fetch(cache, _PAIRS, 2, ingest, tmp_path / "evidence")
    assert report["status"] == "STOP"
    assert report["existing_unchanged"] is True
    reasons = report["stop_reasons"]
    assert len(reasons) == 2
    assert any(r.startswith("APP/2026-03-03") and "DEGRADED" in r for r in reasons)
    assert any(r.startswith("CROX/2026-03-03") and "event_count 0" in r for r in reasons)


def test_existing_change_stops(tmp_path: Path) -> None:
    fetch = _load()
    cache = _cache(tmp_path)
    manifest = cache / "APP" / "2026-03-04.manifest.json"
    inner = _fake([])

    def ingest(symbol: str, day: str, cache_dir: Path) -> None:
        inner(symbol, day, cache_dir)
        data = json.loads(manifest.read_text(encoding="utf-8"))
        data["ingestion_health"] = "DEGRADED"
        manifest.write_text(json.dumps(data), encoding="utf-8")

    report = fetch.fetch(cache, _PAIRS, 2, ingest, tmp_path / "evidence")
    assert report["status"] == "STOP"
    assert report["existing_unchanged"] is False
    assert any("APP/2026-03-04.manifest.json" in r for r in report["stop_reasons"])


def test_ingest_error_recorded(tmp_path: Path) -> None:
    fetch = _load()
    cache = _cache(tmp_path)
    calls: list[tuple[str, str]] = []
    report = fetch.fetch(cache, _PAIRS, 2, _fake(calls, fail={_PAIRS[0]}), tmp_path / "evidence")
    assert calls == _PAIRS
    assert report["status"] == "STOP"
    rows = {(row["symbol"], row["date"]): row for row in report["pairs"]}
    assert "no tape" in rows[_PAIRS[0]]["error"]
    assert rows[_PAIRS[1]]["error"] == ""
    assert (rows[_PAIRS[1]]["health"], rows[_PAIRS[1]]["event_count"]) == ("HEALTHY", 2)
    assert (cache / "CROX" / "2026-03-03.manifest.json").is_file()
    reasons = report["stop_reasons"]
    assert any(r.startswith("APP/2026-03-03") and "no tape" in r for r in reasons)
    assert not any(r.startswith("CROX/2026-03-03") for r in reasons)


def test_rollback_only_created(tmp_path: Path) -> None:
    fetch = _load()
    cache = _cache(tmp_path / "a")
    existing = fetch.snapshot(cache)
    fetch.fetch(cache, _PAIRS, 2, _fake([]), tmp_path / "evidence_a")
    report = fetch.rollback(cache, tmp_path / "evidence_a" / "created.csv")
    assert len(report["deleted"]) == 4
    assert report["kept"] == []
    assert fetch.snapshot(cache) == existing
    other = _cache(tmp_path / "b")
    fetch.fetch(other, _PAIRS, 2, _fake([]), tmp_path / "evidence_b")
    changed = other / "APP" / "2026-03-03.manifest.json"
    changed.write_text("{}", encoding="utf-8")
    report = fetch.rollback(other, tmp_path / "evidence_b" / "created.csv")
    assert len(report["deleted"]) == 3
    assert report["kept"] == ["APP/2026-03-03.manifest.json: sha256 changed"]
    assert changed.is_file()
