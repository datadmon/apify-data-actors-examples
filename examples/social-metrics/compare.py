"""Compare two public social exports by stable ID. No credentials, network or packages."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

# The ID, time and counters that have the same meaning on both observations.
SPECS = {
    "tiktok-video": ("id", "scrapedAt", ("plays", "likes", "comments", "shares", "saves")),
    "tiktok-profile": ("profileId", "scrapedAt", ("followers", "totalLikes", "videoCount")),
    "instagram-profile": ("id", "scrapedAt", ("followersCount", "postsCount")),
    "threads-post": ("code", "observedAt", ("likes", "replies", "reposts", "quotes")),
}
COLUMNS = ("entity", "status", "earlier_utc", "later_utc", "metric", "earlier", "later", "delta")


def load(path):
    """Read a JSON array, one JSON object per line, or an unmodified CSV export."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        suffix = Path(path).suffix.lower()
        if suffix == ".csv":
            csv.field_size_limit(max(csv.field_size_limit(), 8 * 1024 * 1024))
            reader = csv.DictReader(f, strict=True)
            if reader.fieldnames and len(reader.fieldnames) != len(set(reader.fieldnames)):
                raise ValueError("Duplicate CSV column names.")
            data = list(reader)
        elif suffix in (".jsonl", ".ndjson"):
            data = [json.loads(s) for s in f if s.strip()]
        else:
            data = json.load(f)
    if not isinstance(data, list) or any(not isinstance(r, dict) or None in r for r in data):
        raise ValueError("Expected an array of dataset rows or a table with named columns.")
    return data


def kind(row):
    if row.get("type") in ("video", "profile"):
        return "tiktok-" + row["type"]
    if "code" in row and "observedAt" in row:
        return "threads-post"
    if "id" in row and ("followersCount" in row or "postsCount" in row):
        return "instagram-profile"
    raise ValueError("Unrecognized row. Export all fields, including type, ID and observation time.")


def timestamp(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Missing observation time.")
    value = value.strip()
    when = datetime.fromisoformat(value[:-1] + "+00:00" if value.endswith("Z") else value)
    if when.utcoffset() is None:
        raise ValueError("Observation time needs a timezone.")
    return when.astimezone(timezone.utc)


def count(row, key):
    if key == "likes" and "likesHidden" in row:
        if row["likesHidden"] is not False and str(row["likesHidden"]).lower() != "false":
            return None
    raw = row.get(key)
    if raw is None or raw == "" or raw == "null":
        return None
    if type(raw) not in (str, int) or not re.fullmatch(r"[0-9]+", str(raw)):
        raise ValueError(f"{key} must be a non-negative integer or empty.")
    return int(raw)


def index(rows):
    result = {}
    duplicates = 0
    for n, row in enumerate(rows, 1):
        try:
            group = kind(row)
            key, field, counters = SPECS[group]
            value = row.get(key)
            pattern = r"[a-zA-Z0-9_-]+" if group == "threads-post" else r"[0-9]+"
            if type(value) not in (int, str) or not re.fullmatch(pattern, str(value)):
                raise ValueError(f"Missing or invalid {key}. Check for spreadsheet rounding.")
            entry = (timestamp(row.get(field)), {c: count(row, c) for c in counters})
            identifier = (group, str(value))
            if identifier in result:
                if result[identifier] != entry:
                    raise ValueError("Conflicting observations of the same ID in one file.")
                duplicates += 1
            result[identifier] = entry
        except (ValueError, TypeError, OverflowError) as exc:
            raise ValueError(f"Row {n}. {exc}") from exc
    return result, duplicates


def compare(earlier, later):
    left, duplicates_a = index(earlier)
    right, duplicates_b = index(later)
    groups = sorted({k for k, _ in left.keys() | right.keys()})
    if not groups:
        raise ValueError("Both exports are empty.")
    if len({g.split("-")[0] for g in groups}) > 1:
        raise ValueError("Use one platform per comparison.")
    report = {"duplicateRows": {"earlier": duplicates_a, "later": duplicates_b}, "groups": {}}
    rows = []
    for group in groups:
        metrics = SPECS[group][2]
        old = {item for item in left if item[0] == group}
        new = {item for item in right if item[0] == group}
        summary = report["groups"][group] = {
            "earlier": len(old), "later": len(new), "matched": len(old & new),
            "earlierOnly": len(old - new), "laterOnly": len(new - old), "metrics": {}
        }
        for metric in metrics:
            totals = {"comparable": 0, "missing": 0, "increased": 0, "decreased": 0, "unchanged": 0,
                      "earlier": 0, "later": 0, "delta": 0}
            for key in sorted(old | new):
                time_a, a = left.get(key, (None, {}))
                time_b, b = right.get(key, (None, {}))
                x, y = a.get(metric), b.get(metric)
                difference = None
                if not time_a:
                    status = "later only"
                elif not time_b:
                    status = "earlier only"
                elif time_b <= time_a:
                    raise ValueError("Each matched observation needs a later second timestamp. Check file order.")
                elif x is None or y is None:
                    status = "missing count"
                    totals["missing"] += 1
                else:
                    status = "comparable"
                    difference = y - x
                    totals["comparable"] += 1
                    totals["increased" if difference > 0 else "decreased" if difference < 0 else "unchanged"] += 1
                    totals["earlier"] += x
                    totals["later"] += y
                    totals["delta"] += difference
                # Prefix long numeric IDs to keep spreadsheets from rounding them.
                rows.append((group + ":" + key[1], status,
                             time_a.isoformat() if time_a else "", time_b.isoformat() if time_b else "",
                             metric, x, y, difference))
            if not totals["comparable"]:
                totals.update(earlier=None, later=None, delta=None)
            summary["metrics"][metric] = totals
    return report, rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("earlier", type=Path, help="First export (.json, .jsonl, .ndjson or .csv)")
    parser.add_argument("later", type=Path, help="Second export from the same platform")
    parser.add_argument("--csv", type=Path, help="Create a new file with one row per ID and metric")
    args = parser.parse_args(argv)
    try:
        report, rows = compare(load(args.earlier), load(args.later))
        if args.csv:
            with args.csv.open("x", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(COLUMNS)
                writer.writerows(rows)
    except (OSError, ValueError, csv.Error) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
