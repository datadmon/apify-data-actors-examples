"""Compare agency and supplier names across local Etimad award exports. No network calls."""
import argparse
import csv
import json
import sqlite3
import unicodedata
from contextlib import ExitStack, closing
from datetime import date
from decimal import Decimal
from pathlib import Path


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Repeated JSON key")
        result[key] = value
    return result


def load(text):
    def invalid(_):
        raise ValueError("Non-finite JSON number")
    return json.loads(text, parse_float=Decimal, parse_constant=invalid, object_pairs_hook=unique_keys)


def rows(path):
    with path.open(encoding="utf-8-sig") as f:
        if path.suffix.lower() in {".jsonl", ".ndjson"}:
            for line_number, line in enumerate(f, 1):
                if line.strip():
                    try:
                        yield line_number, load(line)
                    except ValueError as exc:
                        raise ValueError(f"Bad JSON on line {line_number}") from exc
        else:
            data = load(f.read())
            if not isinstance(data, list):
                raise ValueError("Expected an array of tenders or a JSONL file")
            yield from enumerate(data, 1)


def label(value, field, required=False):
    if value is None and not required:
        return ""
    if not isinstance(value, str) or "\0" in value:
        raise ValueError(f"Expected text for {field}")
    cleaned = " ".join(unicodedata.normalize("NFC", value).split())
    if required and not cleaned:
        raise ValueError(f"Empty {field}")
    return cleaned


def halalas(value):
    if value is None:
        return None
    if type(value) not in (int, Decimal) or not 0 <= value <= 90_000_000_000_000:
        raise ValueError("Invalid SAR amount")
    amount = Decimal(value)
    if amount != amount.quantize(Decimal("0.01")):
        raise ValueError("Expected SAR amounts in whole halalas")
    return int(amount * 100)


def sar(amount):
    return "" if amount is None else f"{amount // 100}.{amount % 100:02d}"


class TotalSar:
    """Keep exact integers even when the sum would overflow a SQLite INTEGER."""

    def __init__(self):
        self.total = None

    def step(self, value):
        if value is not None:
            self.total = (self.total or 0) + value

    def finalize(self):
        return sar(self.total)


def lines(row, key):
    source = row.get(key)
    if source is None:
        return []
    if not isinstance(source, list) or any(not isinstance(item, dict) for item in source):
        raise ValueError(f"Expected an array of objects for {key}")
    result = []
    for item in source:
        name = label(item.get("supplier"), "supplier", True)
        other = (halalas(item.get("awardSar")) if key == "awardedSuppliers"
                 else label(item.get("technicalResult"), "technicalResult"))
        result.append([name, halalas(item.get("offerSar")), other])
    # Order can differ on a later export. Retain any line that occurs twice.
    return sorted(result, key=json.dumps)


def facts(row):
    if not isinstance(row, dict):
        raise ValueError("Expected a tender object")
    tid = row.get("tenderId")
    if type(tid) is not int or not 0 < tid <= 2**53 - 1:
        raise ValueError("Expected a positive integer tenderId")
    if type(row.get("statusId")) is not int or row["statusId"] != 15:
        raise ValueError("Use the full awarded-stage JSON export with statusId 15")
    day = label(row.get("publishedDate"), "publishedDate")
    if day and date.fromisoformat(day).isoformat() != day:
        raise ValueError("Expected publishedDate in YYYY-MM-DD")
    bidders = lines(row, "bidders")
    winners = lines(row, "awardedSuppliers")
    if row.get("biddersCount") is not None and (
            type(row["biddersCount"]) is not int or row["biddersCount"] != len(bidders)):
        raise ValueError("biddersCount disagrees with bidders. Check the full export")
    if not winners and (row.get("awardedSupplier") or row.get("awardAnnounced") is True):
        raise ValueError("Missing awardedSuppliers. Export nested fields as JSON")
    data = [label(row.get("referenceNumber"), "referenceNumber"), day,
            label(row.get("agency"), "agency", True), label(row.get("name"), "name"),
            bidders, winners, halalas(row.get("awardTotalSar"))]
    return tid, json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def reconcile(winners, reported):
    if not winners:
        return "no named winner"
    if len({name for name, _, _ in winners}) != len(winners):
        return "repeated winner name"
    if reported is None or any(amount is None for _, _, amount in winners):
        return "missing amount"
    if sum(amount for _, _, amount in winners) != reported:
        return "different total"
    return "reconciled"


def cell(value):
    # Neutralize formula-like text on export. Keep the original JSON for exact labels.
    if isinstance(value, str):
        first = next((c for c in value if not c.isspace() and unicodedata.category(c) not in {"Cc", "Cf"}), "")
        if first and first in "=+-@＝＋－＠":
            return "'" + value
    return value


def outputs(stack, folder):
    def table(name, header):
        if folder is None:
            return lambda *values: None
        handle = stack.enter_context((folder / (name + ".csv")).open(
            "x", newline="", encoding="utf-8-sig"))
        writer = csv.writer(handle)
        writer.writerow(header.split())
        return lambda *values: writer.writerow([cell(v) for v in values])
    return (
        table("tenders", "tenderId referenceNumber publishedDate agency name bidRows winnerRows reportedSar reconciledSar check"),
        table("bids", "tenderId referenceNumber publishedDate agency supplier offerSar technicalResult namedAsWinner"),
        table("winners", "tenderId referenceNumber publishedDate agency supplier offerSar awardSar check"),
        table("agency-suppliers", "agency supplier bidTenders awardedTenders bidsWithoutNamedWinner awardsWithoutMatchingBid unpricedAwards reconciledSar"),
        table("conflicts", "tenderId fileNumber rowNumber"),
    )


def ingest(db, paths):
    db.execute("CREATE TABLE inputs (tid INTEGER, source INTEGER, position INTEGER, data TEXT)")
    for source, path in enumerate(paths, 1):
        try:
            for position, record in rows(path):
                try:
                    tid, data = facts(record)
                except ValueError as exc:
                    raise ValueError(f"row {position}, {exc}") from exc
                db.execute("INSERT INTO inputs VALUES (?,?,?,?)", (tid, source, position, data))
        except ValueError as exc:
            raise ValueError(f"{path.name}, {exc}") from exc
    db.execute("CREATE INDEX by_id ON inputs (tid)")
    db.execute("""CREATE TABLE pairs (
        agency TEXT, supplier TEXT, bid INTEGER, awarded INTEGER, no_winner INTEGER,
        no_bid INTEGER, unknown_price INTEGER, amount INTEGER)""")


def summarize(db, tables):
    tender, bid, win, pair, review = tables
    stats = dict(inputRows=0, repeatedRows=0, conflictingIds=0, conflictingRows=0,
                 tenders=0, bids=0, withNamedWinner=0, noNamedWinner=0, reconciledTenders=0,
                 agencySupplierPairs=0, repeatAwardPairs=0)
    # SQLite's temporary file groups all batches without retaining every input row in RAM.
    for tid, data, last, n in db.execute(
            "SELECT tid, MIN(data), MAX(data), COUNT(*) FROM inputs GROUP BY tid ORDER BY tid"):
        stats["inputRows"] += n
        if data != last:
            stats["conflictingIds"] += 1
            stats["conflictingRows"] += n
            for source, position in db.execute(
                    "SELECT source,position FROM inputs WHERE tid=? ORDER BY source,position", (tid,)):
                review(tid, source, position)
            continue
        stats["repeatedRows"] += n - 1
        ref, day, agency, name, bids, winners, reported = json.loads(data)
        status = reconcile(winners, reported)
        ok = status == "reconciled"
        stats["tenders"] += 1
        stats["bids"] += len(bids)
        stats["withNamedWinner" if winners else "noNamedWinner"] += 1
        stats["reconciledTenders"] += int(ok)
        tender(tid, ref, day, agency, name, len(bids), len(winners), sar(reported),
               sar(reported) if ok else "", status)
        bidders = {supplier for supplier, _, _ in bids}
        awards = {supplier: amount for supplier, _, amount in winners}
        for supplier, offer, result in bids:
            bid(tid, ref, day, agency, supplier, sar(offer), result, int(supplier in awards) if awards else "")
        for supplier, offer, amount in winners:
            win(tid, ref, day, agency, supplier, sar(offer), sar(amount), status)
        # Exactly one observation per agency, supplier and tender. No bid × winner join.
        for supplier in bidders | awards.keys():
            submitted, won = supplier in bidders, supplier in awards
            db.execute("INSERT INTO pairs VALUES (?,?,?,?,?,?,?,?)", (
                agency, supplier, submitted, won, submitted and not awards, won and not submitted,
                won and not ok, awards.get(supplier) if ok else None))
    db.create_aggregate("sar_sum", 1, TotalSar)
    for agency, supplier, bids, wins, missing, unlisted, unknown, amount in db.execute("""
            SELECT agency, supplier, SUM(bid), SUM(awarded), SUM(no_winner),
                   SUM(no_bid), SUM(unknown_price), sar_sum(amount)
              FROM pairs GROUP BY agency, supplier
             ORDER BY SUM(awarded) DESC, agency, supplier"""):
        stats["agencySupplierPairs"] += 1
        stats["repeatAwardPairs"] += int(wins >= 2)
        pair(agency, supplier, bids, wins, missing, unlisted, unknown, "" if unknown else amount)
    return stats


def compare(paths, folder=None):
    with closing(sqlite3.connect("")) as db, ExitStack() as stack:
        if folder is not None and folder.exists():
            raise ValueError("Choose a new output directory")
        ingest(db, paths)
        if folder is not None:
            folder.mkdir()
        return summarize(db, outputs(stack, folder))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="Full awarded tender JSON arrays or JSON Lines exports")
    parser.add_argument("--out", type=Path, help="Write five CSVs into a new directory")
    args = parser.parse_args()
    paths = args.files or [Path(__file__).with_name("sample.json")]
    try:
        counts = compare(paths, args.out)
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(2, f"Cannot compare exports. {exc}\n")
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
