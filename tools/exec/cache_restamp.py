"""Event-cache re-stamp of the S-09 schema-hash change (D-284): manifests only."""

from __future__ import annotations

import argparse
import gzip
import json
import os
from datetime import date
from pathlib import Path
from typing import Any

from feelies.core.events import NBBOQuote, Trade
from feelies.core.serialization import JsonLineEventSerializer
from feelies.storage.disk_event_cache import (
    _CACHE_SEMANTIC_VERSION,
    DiskEventCache,
    _compute_schema_hash,
    _sha256_prefixed,
)

FIRST_EXCLUDED = date(2026, 7, 23)
DECISION = "D-284"

_MANIFEST_SUFFIX = ".manifest.json"
_SERIALIZER = JsonLineEventSerializer()


class Refused(Exception):
    """The re-stamp refuses: nothing further is written."""


def legacy_hash() -> str:
    parts: list[str] = [f"__semantic_version__:{_CACHE_SEMANTIC_VERSION}"]
    for cls in (NBBOQuote, Trade):
        for name, f in sorted(cls.__dataclass_fields__.items()):
            if name == "schema_version":
                continue
            parts.append(f"{cls.__name__}.{name}:{f.type}")
    raw = "\n".join(parts)
    return _sha256_prefixed(raw.encode())


def _manifest_path(cache_dir: Path, symbol: str, day: str) -> Path:
    return cache_dir / symbol / f"{day}{_MANIFEST_SUFFIX}"


def _read_manifest(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_bytes())
    except ValueError as exc:
        raise Refused(f"{path}: unreadable manifest") from exc
    if not isinstance(data, dict):
        raise Refused(f"{path}: manifest is not a JSON object")
    return data


def candidates(cache_dir: Path) -> list[tuple[str, str]]:
    """(symbol, date) of every in-sample manifest at the legacy hash, in sorted order."""
    current, legacy = _compute_schema_hash(), legacy_hash()
    found: list[tuple[str, str]] = []
    for symbol_dir in sorted(p for p in cache_dir.iterdir() if p.is_dir()):
        for path in sorted(symbol_dir.glob(f"*{_MANIFEST_SUFFIX}")):
            day = path.name.removesuffix(_MANIFEST_SUFFIX)
            try:
                parsed = date.fromisoformat(day)
            except ValueError as exc:
                raise Refused(f"{path}: file name is not a date") from exc
            if parsed >= FIRST_EXCLUDED:
                continue
            found_hash = _read_manifest(path).get("event_schema_hash")
            if found_hash == current:
                continue
            if found_hash != legacy:
                raise Refused(f"{path}: unknown event_schema_hash {found_hash!r}")
            found.append((symbol_dir.name, day))
    return found


def _digest(lines: list[bytes]) -> str:
    return _sha256_prefixed(b"\n".join(lines))


def verify_day(cache_dir: Path, symbol: str, day: str) -> str:
    """Checksum, event_count and the C20-9 round-trip; the re-serialized digest."""
    manifest = _read_manifest(_manifest_path(cache_dir, symbol, day))
    raw = (cache_dir / symbol / f"{day}.jsonl.gz").read_bytes()
    if _sha256_prefixed(raw) != manifest.get("checksum"):
        raise Refused(f"{symbol}/{day}: checksum mismatch")
    lines = [line for line in gzip.decompress(raw).decode("utf-8").splitlines() if line.strip()]
    if len(lines) != manifest.get("event_count"):
        raise Refused(
            f"{symbol}/{day}: {len(lines)} lines, event_count {manifest.get('event_count')}"
        )
    out: list[bytes] = []
    for number, line in enumerate(lines, start=1):
        where = f"{symbol}/{day} line {number}"
        try:
            old = json.loads(line)
            event = _SERIALIZER.deserialize(line.encode("utf-8"))
        except ValueError as exc:
            raise Refused(f"{where}: {exc}") from exc
        data = _SERIALIZER.serialize(event)
        new = json.loads(data)
        if old.keys() - new.keys():
            raise Refused(f"{where}: keys removed {sorted(old.keys() - new.keys())}")
        changed = sorted(k for k in old.keys() & new.keys() if old[k] != new[k])
        if changed:
            raise Refused(f"{where}: values changed {changed}")
        added = new.keys() - old.keys()
        if added - {"schema_version"}:
            raise Refused(f"{where}: keys added {sorted(added)}")
        if "schema_version" in added and new["schema_version"] != 1:
            raise Refused(f"{where}: schema_version {new['schema_version']!r}")
        out.append(data)
    return _digest(out)


def _write_atomic(path: Path, data: bytes) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def run(cache_dir: Path, backup_dir: Path, *, dry_run: bool) -> dict[str, Any]:
    current, legacy = _compute_schema_hash(), legacy_hash()
    days = candidates(cache_dir)
    digests = {day: verify_day(cache_dir, *day) for day in days}
    report: dict[str, Any] = {
        "legacy_hash": legacy,
        "current_hash": current,
        "candidates": len(days),
        "verified": len(digests),
        "written": 0,
        "loaded_ok": 0,
    }
    if dry_run:
        return report
    if backup_dir.exists() and any(backup_dir.iterdir()):
        raise Refused(f"{backup_dir}: backup dir is not empty")
    backup_dir.mkdir(parents=True, exist_ok=True)
    index = backup_dir / "index.csv"
    for symbol, day in days:
        path = _manifest_path(cache_dir, symbol, day)
        original = path.read_bytes()
        backup = _manifest_path(backup_dir, symbol, day)
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(original)
        with index.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(f"{symbol},{day},{_sha256_prefixed(original)}\n")
        old = _read_manifest(path)
        new = {k: (current if k == "event_schema_hash" else v) for k, v in old.items()}
        new["restamped_from"] = old["event_schema_hash"]
        new["restamp_decision"] = DECISION
        _write_atomic(path, json.dumps(new, indent=2).encode("utf-8"))
        report["written"] += 1
    cache = DiskEventCache(cache_dir)
    for symbol, day in days:
        events = cache.load(symbol, day)
        if events is None:
            raise Refused(f"{symbol}/{day}: does not load after the re-stamp")
        if _digest([_SERIALIZER.serialize(e) for e in events]) != digests[(symbol, day)]:
            raise Refused(f"{symbol}/{day}: loaded events differ from the verified events")
        report["loaded_ok"] += 1
    return report


def restore(cache_dir: Path, backup_dir: Path) -> dict[str, Any]:
    rows: list[tuple[Path, bytes]] = []
    for line in (backup_dir / "index.csv").read_text(encoding="utf-8").splitlines():
        symbol, day, checksum = line.split(",")
        data = _manifest_path(backup_dir, symbol, day).read_bytes()
        if _sha256_prefixed(data) != checksum:
            raise Refused(f"{symbol}/{day}: backup does not match index.csv")
        rows.append((_manifest_path(cache_dir, symbol, day), data))
    for path, data in rows:
        _write_atomic(path, data)
    return {"restored": len(rows)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("dry-run", "run", "restore"))
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--backup-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.mode == "restore":
            report = restore(args.cache_dir, args.backup_dir)
        else:
            report = run(args.cache_dir, args.backup_dir, dry_run=args.mode == "dry-run")
    except Refused as exc:
        print(f"REFUSED: {exc}")
        return 1
    for key, value in report.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
