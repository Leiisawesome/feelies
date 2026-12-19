"""Previous-day fetch for the in-sample days (D-302 F3 to F5).

The list is every missing previous session of an in-sample day that is not a
half-day, an NYSE holiday or on or after the embargo. The fetch refuses before
any ingest call, hashes the cache before and after, and writes the files it
created to created.csv; rollback deletes only those, while their hash holds.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from collections.abc import Callable, Sequence
from datetime import date
from pathlib import Path
from typing import Any

from feelies.harness.regime_calibration import prior_trading_date
from tools.exec.p14e_runs import EMBARGO_START, HALF_DAYS, NYSE_HOLIDAYS, days

Ingest = Callable[[str, str, Path], None]

_SUFFIXES = (".jsonl.gz", ".manifest.json")
_CREATED_HEADER = "path,sha256"


def _files(symbol: str, day: str) -> list[str]:
    return [f"{symbol}/{day}{suffix}" for suffix in _SUFFIXES]


def _sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def _name_date(name: str) -> date | None:
    try:
        return date.fromisoformat(name[:10])
    except ValueError:
        return None


def fetch_list(cache_dir: Path) -> list[tuple[str, str]]:
    """D-302 F3: sorted (symbol, date) of the previous days to fetch."""
    found: set[tuple[str, str]] = set()
    for symbol, day in days(cache_dir)[0]:
        prior = prior_trading_date(day)
        stamp = date.fromisoformat(prior)
        if stamp in HALF_DAYS or stamp in NYSE_HOLIDAYS or stamp >= EMBARGO_START:
            continue
        if (cache_dir / symbol / f"{prior}.manifest.json").exists():
            continue
        found.add((symbol, prior))
    return sorted(found)


def snapshot(cache_dir: Path) -> dict[str, str | None]:
    """{relative path: sha256} of every cache file; a file named on or after the
    embargo is listed with None and not opened."""
    found: dict[str, str | None] = {}
    for path in sorted(p for p in cache_dir.rglob("*") if p.is_file()):
        stamp = _name_date(path.name)
        later = stamp is not None and stamp >= EMBARGO_START
        found[path.relative_to(cache_dir).as_posix()] = None if later else _sha256(path)
    return found


def _manifest(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def fetch(
    cache_dir: Path,
    pairs: Sequence[tuple[str, str]],
    expected: int,
    ingest: Ingest,
    evidence: Path,
) -> dict[str, Any]:
    """D-302 F5: refuse before any ingest call, then one call per pair in sorted
    order; writes ``evidence/created.csv``. An ingest error is recorded for its
    pair and the run continues."""
    if len(pairs) != expected:
        raise ValueError(f"{len(pairs)} pairs, expected {expected}")
    for symbol, day in pairs:
        if date.fromisoformat(day) >= EMBARGO_START:
            raise ValueError(f"{symbol}/{day} is on or after the embargo {EMBARGO_START}")
    for symbol, day in pairs:
        if any((cache_dir / name).exists() for name in _files(symbol, day)):
            raise ValueError(f"{symbol}/{day} is already cached")
    before = snapshot(cache_dir)
    rows: list[dict[str, Any]] = []
    for symbol, day in sorted(pairs):
        start = time.perf_counter()
        error = ""
        try:
            ingest(symbol, day, cache_dir)
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
        seconds = round(time.perf_counter() - start, 3)
        manifest = _manifest(cache_dir / symbol / f"{day}.manifest.json")
        rows.append(
            {
                "symbol": symbol,
                "date": day,
                "health": manifest.get("ingestion_health"),
                "event_count": manifest.get("event_count"),
                "seconds": seconds,
                "error": error,
            }
        )
    after = snapshot(cache_dir)
    listed = {name for symbol, day in pairs for name in _files(symbol, day)}
    changed = sorted(name for name, digest in before.items() if after.get(name, "") != digest)
    created = sorted(name for name in after if name not in before)
    outside = [name for name in created if name not in listed]
    absent = sorted(listed.difference(created))
    reasons = [f"existing file changed or removed: {name}" for name in changed]
    reasons += [f"new file outside the list: {name}" for name in outside]
    reasons += [f"listed file not created: {name}" for name in absent]
    for row in rows:
        where = f"{row['symbol']}/{row['date']}"
        count = row["event_count"]
        if row["error"]:
            reasons.append(f"{where}: ingest failed: {row['error']}")
        elif row["health"] != "HEALTHY" or type(count) is not int or count <= 0:
            reasons.append(f"{where}: health {row['health']!r}, event_count {count}")
    evidence.mkdir(parents=True, exist_ok=True)
    body = "".join(f"{name},{after[name] or ''}\n" for name in created)
    (evidence / "created.csv").write_bytes((f"{_CREATED_HEADER}\n" + body).encode("utf-8"))
    return {
        "status": "STOP" if reasons else "CLEAN",
        "existing_unchanged": not changed,
        "new_files_exact": not outside and not absent,
        "pairs": rows,
        "created": [(name, after[name]) for name in created],
        "stop_reasons": reasons,
    }


def rollback(cache_dir: Path, created_csv: Path) -> dict[str, list[str]]:
    """Delete each listed file whose sha256 still matches; report and keep the rest."""
    lines = created_csv.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != _CREATED_HEADER:
        raise ValueError(f"{created_csv}: not a created.csv")
    deleted: list[str] = []
    kept: list[str] = []
    for line in lines[1:]:
        name, digest = line.rsplit(",", 1)
        path = cache_dir / name
        if not digest:
            kept.append(f"{name}: not hashed")
        elif not path.is_file():
            kept.append(f"{name}: missing")
        elif _sha256(path) != digest:
            kept.append(f"{name}: sha256 changed")
        else:
            path.unlink()
            deleted.append(name)
    return {"deleted": deleted, "kept": kept}


def ingest_massive(symbol: str, day: str, cache_dir: Path) -> None:
    """One symbol and one day into ``cache_dir`` through ``ingest_data``; the key
    comes from MASSIVE_API_KEY and is removed from any error text."""
    key = os.environ.get("MASSIVE_API_KEY", "")
    if not key:
        raise RuntimeError("MASSIVE_API_KEY is not set")
    from feelies.harness.backtest_runner import ingest_data

    try:
        ingest_data(key, [symbol], day, day, cache_dir=cache_dir)
    except Exception as exc:
        text = str(exc).replace(key, "<MASSIVE_API_KEY>")
        raise RuntimeError(f"{type(exc).__name__}: {text}") from None


def _print_list(cache_dir: Path, out: Path | None) -> int:
    pairs = fetch_list(cache_dir)
    data = ("symbol,date\n" + "".join(f"{s},{d}\n" for s, d in pairs)).encode("utf-8")
    if out is not None:
        out.write_bytes(data)
    stamps = sorted({d for _, d in pairs})
    print(f"PAIRS={len(pairs)}")
    print(f"DATES={len(stamps)}")
    for stamp in stamps:
        print(f"{stamp}={sum(1 for _, d in pairs if d == stamp)}")
    print(f"SHA256={hashlib.sha256(data).hexdigest()}")
    return 0


def _print_fetch(cache_dir: Path, expected: int, evidence: Path) -> int:
    if not os.environ.get("MASSIVE_API_KEY"):
        print("REFUSED: MASSIVE_API_KEY is not set")
        return 2
    try:
        report = fetch(cache_dir, fetch_list(cache_dir), expected, ingest_massive, evidence)
    except ValueError as exc:
        print(f"REFUSED: {exc}")
        return 2
    for row in report["pairs"]:
        print(
            f"{row['symbol']} {row['date']} health={row['health']} "
            f"events={row['event_count']} seconds={row['seconds']} error={row['error'] or '-'}"
        )
    print(f"EXISTING_UNCHANGED={'yes' if report['existing_unchanged'] else 'no'}")
    print(f"NEW_FILES_EXACT={'yes' if report['new_files_exact'] else 'no'}")
    print(f"CREATED={len(report['created'])}")
    print(f"CREATED_CSV_SHA256={_sha256(evidence / 'created.csv')}")
    for reason in report["stop_reasons"]:
        print(f"STOP_REASON {reason}")
    print(f"STATUS={report['status']}")
    return 0 if report["status"] == "CLEAN" else 1


def _print_rollback(cache_dir: Path, created: Path) -> int:
    report = rollback(cache_dir, created)
    print(f"DELETED={len(report['deleted'])}")
    for line in report["kept"]:
        print(f"KEPT {line}")
    return 0 if not report["kept"] else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="the previous days to fetch (D-302 F3)")
    listing.add_argument("--cache-dir", type=Path, required=True)
    listing.add_argument("--out", type=Path)
    run = commands.add_parser("fetch", help="fetch the list once (D-302 F4, F5)")
    run.add_argument("--cache-dir", type=Path, required=True)
    run.add_argument("--expected", type=int, required=True)
    run.add_argument("--evidence", type=Path, required=True)
    undo = commands.add_parser("rollback", help="delete the files a fetch created")
    undo.add_argument("--cache-dir", type=Path, required=True)
    undo.add_argument("--created", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "list":
        return _print_list(args.cache_dir, args.out)
    if args.command == "fetch":
        return _print_fetch(args.cache_dir, args.expected, args.evidence)
    return _print_rollback(args.cache_dir, args.created)


if __name__ == "__main__":
    raise SystemExit(main())
