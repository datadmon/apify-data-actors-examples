"""Combine full JSON or JSONL exports of Dubai DLD and Abu Dhabi ADREC sales.

Run with Python 3.10 or later. Input is local. This command never starts a paid run.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import date
import json
import math
from pathlib import Path
import re
import sys

COLUMNS = (
    "emirate", "transactionDate", "dateBasis", "municipality", "district", "community",
    "project", "propertyClass", "propertyTypeSource", "bedrooms", "offPlan", "saleSequence",
    "transactionValueAed", "areaSqm", "pricePerSqmAed", "soldShare", "transactionNumber", "sourceRow",
)
DUBAI = "Dubai"
ABU = "Abu Dhabi"


def read_items(path: Path, expected: int | None = None) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig").strip()
    if not text:
        raise ValueError(f"{path.name} is empty. Use [] for a verified empty dataset.")
    if text.startswith("["):
        items = json.loads(text)
    else:
        items = [json.loads(line) for line in text.splitlines() if line.strip()]
    if not isinstance(items, list) or any(not isinstance(row, dict) for row in items):
        raise ValueError(f"Expected an array of objects or JSON Lines in {path.name}")
    if expected is not None and len(items) != expected:
        raise ValueError(
            f"{path.name} row count is {len(items)}, expected {expected}. "
            "Check the dataset count and download all rows from the existing run."
        )
    return items


def dubai_bedrooms(rooms) -> int | None:
    label = str(rooms or "").strip().lower()
    if label == "studio":
        return 0
    match = re.fullmatch(r"(\d+)\s*b/r", label)
    return int(match[1]) if match else None


def category(emirate: str, row: dict) -> tuple[str, str]:
    kind = row.get("propertyType") or ""
    if emirate == DUBAI:
        sub = row.get("propertySubType") or ""
        label = " / ".join(filter(None, (kind, sub)))
        if kind == "Land":
            return "land", label
        return {
            ("Unit", "Flat"): "apartment",
            ("Unit", "Hotel Apartment"): "hotel_apartment",
            ("Building", "Villa"): "villa",
            ("Unit", "Office"): "office",
            ("Unit", "Shop"): "retail",
        }.get((kind, sub), "other"), label
    label = " / ".join(filter(None, (row.get("assetClass"), kind)))
    normalized = kind.strip().lower()
    if normalized == "townhouse / attached villa":
        return "townhouse_or_attached_villa", label
    if normalized.startswith("plot for ") or normalized.endswith(" plot"):
        return "land", label
    direct = {"apartment", "duplex", "penthouse", "villa", "office", "retail"}
    return normalized if normalized in direct else "other", label


def number(row: dict, key: str):
    value = row.get(key)
    if value is not None and (type(value) not in (int, float) or not math.isfinite(value)):
        raise ValueError(f"{key} must be a number or null")
    return value


def map_sale(emirate: str, index: int, row: dict) -> dict | None:
    dubai = emirate == DUBAI
    if dubai:
        group = row.get("group")
        if group in {"Mortgage", "Mortgages", "Gifts", "Gift"}:
            return None
        if group != "Sales" or not row.get("transactionNumber"):
            raise ValueError("Expected a Dubai export with group and transactionNumber")
    elif emirate != ABU or "group" in row or "municipality" not in row or "soldAreaSqm" not in row:
        raise ValueError("Expected an Abu Dhabi export with municipality and soldAreaSqm")
    day = row.get("transactionDate")
    if not isinstance(day, str) or date.fromisoformat(day).isoformat() != day:
        raise ValueError("Expected a transactionDate in YYYY-MM-DD format")
    amount = number(row, "transactionValueAed")
    if amount is None:
        raise ValueError("Missing transactionValueAed")
    if row.get("offPlan") is not None and type(row["offPlan"]) is not bool:
        raise ValueError("Expected a boolean or null for offPlan")
    kind, label = category(emirate, row)
    return {
        "emirate": emirate, "transactionDate": day,
        "dateBasis": "DLD registration" if dubai else "ADREC sale application",
        "municipality": None if dubai else row.get("municipality"),
        "district": row.get("area" if dubai else "district"),
        "community": None if dubai else row.get("community"), "project": row.get("project"),
        "propertyClass": kind, "propertyTypeSource": label,
        "bedrooms": dubai_bedrooms(row.get("rooms")) if dubai else number(row, "bedrooms"),
        "offPlan": row.get("offPlan"), "saleSequence": None if dubai else row.get("saleSequence"),
        "transactionValueAed": amount, "areaSqm": number(row, "actualAreaSqm" if dubai else "soldAreaSqm"),
        "pricePerSqmAed": number(row, "pricePerSqmAed"),
        "soldShare": None if dubai else number(row, "soldShare"),
        "transactionNumber": row["transactionNumber"] if dubai else None, "sourceRow": index,
    }


def merge(dubai, abu):
    stats = Counter()
    output = []
    for emirate, items in ((DUBAI, dubai), (ABU, abu)):
        for index, row in enumerate(items, 1):
            try:
                mapped = map_sale(emirate, index, row)
            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"{emirate} row {index}. {error}") from error
            if mapped is None:
                stats["excludedDubaiNonSales"] += 1
                continue
            stats[emirate] += 1
            if mapped["soldShare"] is not None and mapped["soldShare"] < 1:
                stats["partialAbuDhabiSales"] += 1
            output.append(mapped)
    # Repeated numbers and identical public fields can describe different units.
    output.sort(key=lambda r: (r["transactionDate"], r["emirate"], r["sourceRow"]))
    return output, dict(stats)


def csv_cell(value):
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dubai", type=Path, required=True)
    parser.add_argument("--abu-dhabi", type=Path, required=True)
    parser.add_argument("--dubai-rows", type=int, help="Dubai dataset row count before filtering")
    parser.add_argument("--abu-dhabi-rows", type=int, help="Abu Dhabi dataset row count")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        rows, stats = merge(read_items(args.dubai, args.dubai_rows),
                            read_items(args.abu_dhabi, args.abu_dhabi_rows))
        with args.out.open("x", newline="", encoding="utf-8-sig") as stream:
            writer = csv.DictWriter(stream, fieldnames=COLUMNS)
            writer.writeheader()
            for row in rows:
                writer.writerow({k: csv_cell(v) for k, v in row.items()})
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"sales": len(rows), **stats}), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
