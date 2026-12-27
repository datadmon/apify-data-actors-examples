"""Check an NSE ESTIMATE or load local announcement and financial result exports into SQLite.

No network access. Run without arguments for an in-memory demo. See README.md for SQL examples.
"""
import argparse
from contextlib import closing
from datetime import date
from decimal import Decimal, ROUND_CEILING
from hashlib import sha256
import json
from pathlib import Path
import sqlite3

REPORTS = {"announcements", "financialResults"}
SAMPLE = Path(__file__).with_name("sample.json")
TABLE = """CREATE TABLE IF NOT EXISTS nse_filings (
    report_type TEXT NOT NULL, filing_id TEXT NOT NULL, version TEXT NOT NULL,
    filed_on TEXT NOT NULL, symbol TEXT, isin TEXT, category TEXT, period_start TEXT,
    period_end TEXT, basis TEXT, currency TEXT, revenue TEXT, net_profit TEXT,
    eps_basic TEXT, source_url TEXT, row_json TEXT NOT NULL,
    PRIMARY KEY (report_type, filing_id, version)
)"""
INSERT = """INSERT INTO nse_filings VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(report_type, filing_id, version) DO NOTHING"""
APP_ID = 0x4E534546


def number_of_rows(value):
    if type(value) is not int or value < 0:
        raise ValueError("Expected a nonnegative integer count")
    return value


def cost(record):
    """Recalculate from the unit price. Older ESTIMATE records round the event fee."""
    if (not isinstance(record, dict) or record.get("complete", True) is not True
            or record.get("errors") != [] or record.get("exact") is not True
            or record.get("upperBound") is not False):
        raise ValueError("Use a complete, exact ESTIMATE with no failed reports")
    reports = record.get("reports")
    if not isinstance(reports, list) or not reports:
        raise ValueError("Missing report counts")
    names = set()
    full = limited = 0
    limit = number_of_rows(record.get("maxItemsNow"))
    for r in reports:
        if (not isinstance(r, dict) or r.get("report") not in REPORTS
                or r.get("report") in names or r.get("exact") is not True
                or r.get("upperBound") is not False or r.get("error")):
            raise ValueError("Check report type and count. Use only announcements and financialResults")
        names.add(r["report"])
        n = number_of_rows(r.get("estimatedRows"))
        m = number_of_rows(r.get("rowsWithMaxItems"))
        if m != (min(n, limit) if limit else n):
            raise ValueError("Per-report limit and count disagree")
        full += n
        limited += m
    if (full != number_of_rows(record.get("estimatedRows"))
            or limited != number_of_rows(record.get("estimatedRowsWithMaxItems"))):
        raise ValueError("Report counts do not add up")
    filters = record.get("filters")
    if not isinstance(filters, dict) or set(filters.get("reports") or []) != names:
        raise ValueError("Not every requested report was counted")
    price = record.get("unitPriceUsd")
    if type(price) not in (Decimal, int, float) or not Decimal(str(price)).is_finite() or price <= 0:
        raise ValueError("Missing positive plan price")
    rate = Decimal(str(price))

    def fees(rows, reported):
        exact = rows * rate
        value = record.get(reported)
        # Older builds rounded to four decimal places. Tolerate at most half of that unit.
        if (type(value) not in (Decimal, int, float) or not Decimal(str(value)).is_finite()
                or abs(exact - Decimal(str(value))) > Decimal(".00005")):
            raise ValueError("Quoted cost and row price disagree")
        return {"rows": rows, "event_usd": format(exact.normalize(), "f"),
                "limit_usd": str(exact.quantize(Decimal(".01"), rounding=ROUND_CEILING))}

    return {"unit_usd": str(rate),
            "with_current_maxItems": fees(limited, "estimatedCostWithMaxItemsUsd"),
            "without_row_limit": fees(full, "estimatedCostUsd")}


def read_rows(path):
    """JSON Lines keeps memory bounded even on a full year of announcements."""
    with path.open(encoding="utf-8-sig") as stream:
        if path.suffix.lower() in {".jsonl", ".ndjson"}:
            for i, line in enumerate(stream, 1):
                if line.strip():
                    try:
                        yield i, json.loads(line)
                    except json.JSONDecodeError as exc:
                        raise ValueError(f"{path} line {i} is invalid JSON") from exc
        else:
            rows = json.load(stream)
            if not isinstance(rows, list):
                raise ValueError(f"{path} must be a JSON array or use .jsonl for one record per line")
            yield from enumerate(rows, 1)


def values(row):
    if not isinstance(row, dict) or row.get("reportType") not in REPORTS or row.get("exchange") != "NSE":
        raise ValueError("Expected an NSE announcement or financialResults row")
    filing_id = row.get("id")
    if type(filing_id) not in (str, int) or not str(filing_id).strip():
        raise ValueError("Missing filing ID")
    if not row.get("date"):
        raise ValueError("Missing filing date")
    for key in ("date", "periodStart", "periodEnd"):
        if row.get(key) is not None and date.fromisoformat(row[key]).isoformat() != row[key]:
            raise ValueError(f"{key} should be YYYY-MM-DD")
    # Capture distinct versions under a stable filing ID without treating download time as a revision.
    business = {k:v for k,v in row.items() if k not in ("scrapedAt","changeType")}
    business["id"] = str(filing_id)
    raw = json.dumps(business, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    version = sha256(raw.encode("utf-8")).hexdigest()
    def monetary(key):
        amount = row.get(key)
        if amount is None:
            return None
        if type(amount) not in (float,int):
            raise ValueError(f"{key} must be a JSON number or null")
        return str(amount)
    return (row["reportType"],str(filing_id),version,row["date"],row.get("symbol"),
            row.get("isin"),row.get("category"),row.get("periodStart"),row.get("periodEnd"),
            row.get("basis"),row.get("currency"),monetary("revenue"),monetary("netProfit"),
            monetary("epsBasic"),row.get("xbrlUrl") or row.get("attachmentUrl"),raw)


def load(db, paths, expected_rows=None):
    paths = list(paths)
    if expected_rows is not None:
        if len(expected_rows) != len(paths):
            raise ValueError("Give one row count per export, in the same order as the files")
        expected_rows = [number_of_rows(n) for n in expected_rows]
    seen = 0
    with db:
        db.execute("BEGIN IMMEDIATE")
        application = db.execute("PRAGMA application_id").fetchone()[0]
        if application != APP_ID:
            if application or db.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone():
                raise ValueError("Choose an empty database or one created by this script")
            db.execute(f"PRAGMA application_id = {APP_ID}")
        db.execute(TABLE)
        db.execute("CREATE INDEX IF NOT EXISTS nse_dates ON nse_filings(symbol, filed_on)")
        db.execute("CREATE INDEX IF NOT EXISTS nse_periods ON nse_filings(symbol, period_end, basis)")
        before = db.total_changes
        for index, path in enumerate(paths):
            start = seen
            for line, row in read_rows(path):
                try:
                    db.execute(INSERT, values(row))
                except (ValueError, TypeError, sqlite3.Error) as exc:
                    raise ValueError(f"{path}, record {line}. {exc}") from exc
                seen += 1
            if expected_rows is not None and seen - start != expected_rows[index]:
                raise ValueError(f"{path} expected {expected_rows[index]} rows, read {seen - start}")
        added = db.total_changes - before
        filings, variants = db.execute("""
            SELECT count(*), coalesce(sum(n>1),0) FROM (
              SELECT count(*) AS n FROM nse_filings GROUP BY report_type,filing_id
            )""").fetchone()
    return {"read":seen,"new_versions":added,"unchanged":seen-added,
            "distinct_filings":filings,"ids_with_multiple_versions":variants}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    quote = commands.add_parser("cost", help="check a downloaded ESTIMATE record")
    quote.add_argument("estimate", type=Path)
    ingest = commands.add_parser("load", help="load a JSON array or stream .jsonl exports")
    ingest.add_argument("db", type=Path)
    ingest.add_argument("exports", type=Path, nargs="+")
    ingest.add_argument("--expected-rows", type=int, nargs="+", metavar="N",
                        help="check each file against its dataset row count before committing")
    args = parser.parse_args()
    try:
        if args.command == "cost":
            result = cost(json.loads(args.estimate.read_text(encoding="utf-8-sig"), parse_float=Decimal))
        else:
            demo = args.command is None
            with closing(sqlite3.connect(":memory:" if demo else args.db)) as db:
                result = load(db, [SAMPLE], [4]) if demo else load(db, args.exports, args.expected_rows)
                if demo:
                    result["sample_results"] = db.execute(
                        "SELECT symbol,period_end,basis,net_profit,eps_basic FROM nse_filings "
                        "WHERE report_type='financialResults' ORDER BY basis").fetchall()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, TypeError, ArithmeticError, sqlite3.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
