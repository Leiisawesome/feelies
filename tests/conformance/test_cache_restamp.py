"""Constructed-cache checks for the event-cache re-stamp tool (D-284)."""

from __future__ import annotations

import gzip
import hashlib
import json
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest

from feelies.core.events import NBBOQuote, Trade
from feelies.core.serialization import JsonLineEventSerializer
from feelies.storage.disk_event_cache import DiskEventCache, _compute_schema_hash

_SERIALIZER = JsonLineEventSerializer()
_OLD_DAY = "2026-03-02"
_OTHER_OLD_DAY = "2026-03-03"
_CURRENT_DAY = "2026-03-04"
_EMBARGO_DAY = "2026-07-23"


def _load():
    import tools.exec.cache_restamp as restamp

    return restamp


def _events(symbol: str) -> list[NBBOQuote | Trade]:
    return [
        NBBOQuote(
            timestamp_ns=1_000,
            correlation_id="q1",
            sequence=1,
            symbol=symbol,
            bid=Decimal("10.01"),
            ask=Decimal("10.03"),
            bid_size=100,
            ask_size=200,
            exchange_timestamp_ns=900,
            conditions=(1, 2),
        ),
        Trade(
            timestamp_ns=2_000,
            correlation_id="t1",
            sequence=2,
            symbol=symbol,
            price=Decimal("10.02"),
            size=50,
            trade_id="x1",
            exchange_timestamp_ns=1_900,
        ),
        NBBOQuote(
            timestamp_ns=3_000,
            correlation_id="q2",
            sequence=3,
            symbol=symbol,
            bid=Decimal("10.00"),
            ask=Decimal("10.04"),
            bid_size=300,
            ask_size=400,
            exchange_timestamp_ns=2_900,
        ),
    ]


def _old_day(
    cache: Path,
    symbol: str,
    day: str,
    *,
    schema_hash: str | None = None,
    drop: str | None = None,
) -> None:
    lines = []
    for index, event in enumerate(_events(symbol)):
        obj = json.loads(_SERIALIZER.serialize(event))
        del obj["schema_version"]
        if drop is not None and index == 1:
            del obj[drop]
        lines.append(json.dumps(obj).encode("utf-8"))
    data = gzip.compress(b"\n".join(lines), mtime=0)
    directory = cache / symbol
    directory.mkdir(parents=True, exist_ok=True)
    (directory / f"{day}.jsonl.gz").write_bytes(data)
    manifest = {
        "symbol": symbol,
        "date": day,
        "event_count": 3,
        "quotes_count": 2,
        "trades_count": 1,
        "checksum": f"sha256:{hashlib.sha256(data).hexdigest()}",
        "event_schema_hash": _load().legacy_hash() if schema_hash is None else schema_hash,
        "normalizer_version": "1",
        "created_at": "2026-04-01T00:00:00Z",
        "ingestion_health": "HEALTHY",
    }
    (directory / f"{day}.manifest.json").write_text(json.dumps(manifest, indent=2), "utf-8")


def _current_day(cache: Path, symbol: str, day: str) -> None:
    DiskEventCache(cache).save(symbol, day, _events(symbol), ingestion_health="HEALTHY")


def _snapshot(root: Path) -> dict[str, bytes]:
    if not root.exists():
        return {}
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def _manifest(cache: Path, symbol: str, day: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads((cache / symbol / f"{day}.manifest.json").read_text("utf-8"))
    return data


def _digest(events: list[NBBOQuote | Trade]) -> str:
    joined = b"\n".join(_SERIALIZER.serialize(event) for event in events)
    return f"sha256:{hashlib.sha256(joined).hexdigest()}"


def test_old_day_loads_after_run_with_same_digest(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    _old_day(cache, "AAA", _OLD_DAY)
    before = _manifest(cache, "AAA", _OLD_DAY)
    data_before = (cache / "AAA" / f"{_OLD_DAY}.jsonl.gz").read_bytes()
    assert DiskEventCache(cache).unusable_reason("AAA", _OLD_DAY) is not None
    assert DiskEventCache(cache).load("AAA", _OLD_DAY) is None
    verified = restamp.verify_day(cache, "AAA", _OLD_DAY)

    report = restamp.run(cache, tmp_path / "backup", dry_run=False)

    assert report["written"] == 1
    assert report["loaded_ok"] == 1
    loaded = DiskEventCache(cache).load("AAA", _OLD_DAY)
    assert loaded == _events("AAA")
    assert _digest(loaded) == verified
    assert (cache / "AAA" / f"{_OLD_DAY}.jsonl.gz").read_bytes() == data_before
    after = _manifest(cache, "AAA", _OLD_DAY)
    assert list(after) == [*before, "restamped_from", "restamp_decision"]
    assert after["event_schema_hash"] == _compute_schema_hash()
    assert after["restamped_from"] == restamp.legacy_hash()
    assert after["restamp_decision"] == "D-284"
    for key, value in before.items():
        if key != "event_schema_hash":
            assert after[key] == value


def test_current_hash_day_is_unchanged(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    _current_day(cache, "BBB", _CURRENT_DAY)
    _old_day(cache, "AAA", _OLD_DAY)
    before = _snapshot(cache / "BBB")

    restamp.run(cache, tmp_path / "backup", dry_run=False)

    assert _snapshot(cache / "BBB") == before


def test_embargoed_day_is_neither_opened_nor_changed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    _old_day(cache, "AAA", _OLD_DAY)
    _old_day(cache, "AAA", _EMBARGO_DAY)
    (cache / "AAA" / f"{_EMBARGO_DAY}.jsonl.gz").write_bytes(b"corrupt")
    before = {name: data for name, data in _snapshot(cache).items() if _EMBARGO_DAY in name}
    opened: list[str] = []
    real_open = Path.open

    def spy(self: Path, *args: Any, **kwargs: Any) -> Any:
        opened.append(self.name)
        return real_open(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", spy)

    report = restamp.run(cache, tmp_path / "backup", dry_run=False)

    monkeypatch.undo()
    assert report["written"] == 1
    assert [name for name in opened if _EMBARGO_DAY in name] == []
    after = {name: data for name, data in _snapshot(cache).items() if _EMBARGO_DAY in name}
    assert after == before


def test_checksum_mismatch_refuses_before_any_write(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    backup = tmp_path / "backup"
    _old_day(cache, "AAA", _OLD_DAY)
    _old_day(cache, "AAA", _OTHER_OLD_DAY)
    path = cache / "AAA" / f"{_OTHER_OLD_DAY}.manifest.json"
    manifest = json.loads(path.read_text("utf-8"))
    manifest["checksum"] = "sha256:" + "0" * 64
    path.write_text(json.dumps(manifest, indent=2), "utf-8")
    before = _snapshot(cache)

    with pytest.raises(restamp.Refused):
        restamp.run(cache, backup, dry_run=False)

    assert _snapshot(cache) == before
    assert _snapshot(backup) == {}


def test_line_missing_a_key_refuses_before_any_write(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    backup = tmp_path / "backup"
    _old_day(cache, "AAA", _OLD_DAY)
    _old_day(cache, "AAA", _OTHER_OLD_DAY, drop="source_layer")
    before = _snapshot(cache)

    with pytest.raises(restamp.Refused):
        restamp.run(cache, backup, dry_run=False)

    assert _snapshot(cache) == before
    assert _snapshot(backup) == {}


def test_third_hash_refuses_candidates(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    _old_day(cache, "AAA", _OLD_DAY, schema_hash="sha256:" + "1" * 64)

    with pytest.raises(restamp.Refused):
        restamp.candidates(cache)


def test_non_empty_backup_dir_refuses(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    backup = tmp_path / "backup"
    _old_day(cache, "AAA", _OLD_DAY)
    backup.mkdir()
    (backup / "existing.txt").write_bytes(b"x")
    before = _snapshot(cache)

    with pytest.raises(restamp.Refused):
        restamp.run(cache, backup, dry_run=False)

    assert _snapshot(cache) == before
    assert _snapshot(backup) == {"existing.txt": b"x"}


def test_dry_run_writes_nothing(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    backup = tmp_path / "backup"
    _old_day(cache, "AAA", _OLD_DAY)
    _old_day(cache, "BBB", _OLD_DAY)
    _current_day(cache, "CCC", _CURRENT_DAY)
    before = _snapshot(cache)

    report = restamp.run(cache, backup, dry_run=True)

    assert report["candidates"] == 2
    assert report["verified"] == 2
    assert report["written"] == 0
    assert _snapshot(cache) == before
    assert not backup.exists()


def test_restore_returns_original_manifests(tmp_path: Path) -> None:
    restamp = _load()
    cache = tmp_path / "cache"
    backup = tmp_path / "backup"
    _old_day(cache, "AAA", _OLD_DAY)
    _old_day(cache, "AAA", _OTHER_OLD_DAY)
    _current_day(cache, "BBB", _CURRENT_DAY)
    before = _snapshot(cache)

    assert restamp.run(cache, backup, dry_run=False)["written"] == 2
    second = restamp.run(cache, tmp_path / "backup2", dry_run=False)
    assert second["candidates"] == 0
    assert second["written"] == 0
    assert _snapshot(cache) != before

    assert restamp.restore(cache, backup)["restored"] == 2
    assert _snapshot(cache) == before
