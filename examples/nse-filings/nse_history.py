"""One-off imports of NSE equity announcements. Preview is offline. Only buy can start a paid export."""
import argparse
from calendar import monthrange
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sqlite3
from tempfile import NamedTemporaryFile, TemporaryDirectory

from nse_filings import cost, load

ACTOR = "eSClXUsJuOu5RdzmW"  # data_daemon/nse-corporate-announcements
IST = timezone(timedelta(hours=5, minutes=30))
TIMEOUT = 3600


class OrderError(ValueError):
    """Safe to show at the command line."""


def check(condition, message):
    if not condition:
        raise OrderError(message)


def windows(first, last):
    """Inclusive dates. Split the two 2026 months in our sample that exceeded 20,000 rows."""
    current, stop = date.fromisoformat(first), date.fromisoformat(last)
    check(current <= stop <= datetime.now(IST).date(), "Check the date order and the last date in India")
    while current <= stop:
        end = monthrange(current.year, current.month)[1]
        if current.year == 2026 and current.month in (5, 8) and current.day <= 15:
            end = 15
        tail = min(stop, current.replace(day=end))
        yield current.isoformat(), tail.isoformat()
        current = tail + timedelta(days=1)


def request(first, last, rows=None):
    return {"reports": ["announcements"], "segments": ["equities"], "fromDate": first,
            "toDate": last, "maxItems": 0 if rows is None else rows, "estimateOnly": rows is None}


def dates(first, last):
    return first if first == last else f"{first} to {last}"


def save_once(path, obj):
    # Never truncate an existing receipt. A pending marker must reach disk before a paid POST.
    with path.open("x", encoding="utf-8") as out:
        json.dump(obj, out, indent=2)
        out.flush()
        os.fsync(out.fileno())


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def identity(value):
    check(isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9]{17}", value), "Invalid Apify run or storage ID")
    return value


def submit(client, body, limit, build="latest"):
    # Do not retry an ambiguous POST. The initial response can already represent a billable run.
    result = client.actor(ACTOR).start(run_input=body, max_total_charge_usd=limit, timeout_secs=TIMEOUT,
                                        build=build, restart_on_error=False, wait_for_finish=0)
    return identity((result or {}).get("id"))


def receipt(client, run_id, body, limit, *, partial=False):
    run = client.run(identity(run_id)).wait_for_finish(wait_secs=TIMEOUT)
    statuses = ("SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT") if partial else ("SUCCEEDED",)
    check(run and run.get("id") == run_id and run.get("actId") == ACTOR and run.get("status") in statuses,
          f"Check run {run_id} in Apify. No replacement will be started.")
    store = client.key_value_store(identity(run["defaultKeyValueStoreId"]))
    actual = store.get_record("INPUT")["value"]
    check(all(actual.get(k) == v for k, v in body.items())
          and all(not actual.get(k) for k in ("symbols", "symbol", "categories", "keywords", "onlyNew")),
          "The submitted dates, filters or report do not match this order")
    active = run.get("options", {}).get("maxTotalChargeUsd")
    check(active is not None, "Missing effective spending limit. Check the run in Apify.")
    actual_limit = Decimal(str(active))
    if partial:
        check(actual_limit.is_finite() and 0 < actual_limit <= limit, "Unexpected effective spending limit")
    else:
        check(actual_limit == limit, "The platform charge limit differs from the requested one")
    return run, store


def line(first, last, build, record):
    verified = cost(record)
    check(re.fullmatch(r"\d+\.\d+\.\d+", build) and record["maxItemsNow"] == 0
          and record["reports"][0]["range"] == dates(first, last)
          and record["filters"] in ({"reports": ["announcements"]},
                                     {"reports": ["announcements"], "segments": ["equities"]}),
          "Expected a complete, unfiltered count for the requested equity dates")
    return {"first": first, "last": last, "build": build, **verified["without_row_limit"]}


def quote(client, folder, first, last):
    periods = list(windows(first, last))
    folder.mkdir()  # A different quote must not overwrite an order or any receipts.
    records = []
    for start, end in periods:
        body = request(start, end)
        rid = submit(client, body, Decimal("0"))
        run, store = receipt(client, rid, body, Decimal("0"))
        check(not any((run.get("chargedEventCounts") or {}).values()), "Unexpected charge in a count run")
        estimate = store.get_record("ESTIMATE")["value"]
        line(start, end, run["buildNumber"], estimate)
        records.append({"run": rid, "build": run["buildNumber"], "estimate": estimate})
    save_once(folder / "quotes.json", {"first": first, "last": last, "records": records})
    return plan(folder)


def plan(folder):
    saved = read(folder / "quotes.json")
    ranges = list(windows(saved["first"], saved["last"]))
    check(len(ranges) == len(saved["records"]), "Missing or extra quote windows")
    lines = [line(a, b, r["build"], r["estimate"]) for (a, b), r in zip(ranges, saved["records"])]
    total = sum(Decimal(w["limit_usd"]) for w in lines)
    return {"windows": lines, "rows": sum(w["rows"] for w in lines), "combined_limits_usd": str(total)}


def digest(file):
    h = sha256()
    with file.open("rb") as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(data)
    return h.hexdigest()


def completion(w):
    n = w["rows"]
    noun = "announcement" if n == 1 else "announcements"
    return f"Saved {n:,} {noun} ({dates(w['first'], w['last'])})."


def deliver(client, w, run_id, output):
    n = w["rows"]
    first, last = w["first"], w["last"]
    run, _ = receipt(client, run_id, request(first, last, n), Decimal(w["limit_usd"]))
    check(run["buildNumber"] == w["build"], "Run and quote builds differ")
    check(run.get("statusMessage") == completion(w), f"Check the completion message for {run_id}. Dates may be incomplete.")
    event_counts = run.get("chargedEventCounts") or {}
    check(event_counts.get("filing") == n and sum(event_counts.values()) == n,
          "Charged count differs from the quote. Wait for it to settle and collect again.")
    download(client, run, first, last, n, output)


def download(client, run, first, last, n, output):
    """Verify the dataset link, count, paging, filing IDs and dates before publishing the local file."""
    run_id = run["id"]
    dataset_id = identity(run["defaultDatasetId"])
    ds = client.dataset(dataset_id)
    info = ds.get()
    check(info and info.get("id") == dataset_id and info.get("actRunId") == run_id and info.get("itemCount") == n,
          "Run, dataset and expected count disagree")
    seen = set()
    with NamedTemporaryFile("w", dir=output.parent, encoding="utf-8", delete=False) as tmp:
        partial = Path(tmp.name)
        try:
            while len(seen) < n:
                page = ds.list_items(offset=len(seen), limit=min(1000, n - len(seen)), clean=False)
                check(page.total == n and page.offset == len(seen) and page.items
                      and len(page.items) <= n - len(seen) and page.count == len(page.items),
                      "Download is short or its offset changed")
                for row in page.items:
                    key = row.get("id")
                    try:
                        filed = date.fromisoformat(row.get("date")).isoformat()
                    except (TypeError, ValueError):
                        raise OrderError("Missing or invalid filing date in the dataset") from None
                    check(row.get("exchange") == "NSE" and row.get("reportType") == "announcements"
                          and row.get("segment") == "equities" and first <= filed <= last
                          and type(key) in (str, int) and str(key).strip() and str(key).strip() not in seen,
                          "Unexpected or repeated filing in the dataset")
                    seen.add(str(key).strip())
                    tmp.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
            tmp.close()
            os.replace(partial, output)
        finally:
            tmp.close()
            partial.unlink(missing_ok=True)


def dollars(text):
    amount = Decimal(text)
    check(amount.is_finite() and amount > 0 and amount == amount.quantize(Decimal(".01")),
          "Set a positive total limit in dollars and cents")
    return amount


def verify_receipts(folder, targets, approved, attach):
    """Only a contiguous prefix can have been submitted. Check the whole folder before any purchase."""
    expected = {w["first"] for w in targets}
    for suffix in (".pending", ".run", ".done", ".jsonl"):
        for path in folder.glob("*" + suffix):
            check(approved and path.stem in expected, "Missing approval or unrelated receipts. Check the original folder.")
    gap = False
    for w in targets:
        key = w["first"]
        pending, saved, done, data = (folder / (key + ext) for ext in (".pending", ".run", ".done", ".jsonl"))
        if not pending.exists():
            check(not (saved.exists() or done.exists() or data.exists()), "Missing pending receipt. Check Apify.")
            gap = True
            continue
        check(not gap and read(pending) == w, "Incomplete or changed receipts. Check the original folder.")
        if not saved.exists():
            check(not (done.exists() or data.exists()), "Missing run receipt. Check the original folder.")
            check(attach and attach[0] == key,
                  f"Check Apify for a run starting on {key}. Attach the run ID before proceeding.")
        else:
            rid = identity(read(saved)["id"])
            if done.exists():
                record = read(done)
                check(record["run"] == rid and re.fullmatch("[0-9a-f]{64}", record["sha256"]),
                      "Completed receipt changed. Check the original folder.")
        gap = not done.exists()


def recover_partial(client, folder, first, run_id):
    """Save an incomplete window for inspection without approving it, importing it or starting a run."""
    order = plan(folder)
    check(read(folder / "approved.json") == order, "Keep the original quotes and approval together.")
    targets = {w["first"]: w for w in order["windows"] if w["rows"]}
    check(first in targets, "Use the first date of the incomplete window.")
    identity(run_id)
    verify_receipts(folder, targets.values(), True, (first, run_id))
    w = targets[first]
    saved = folder / (first + ".run")
    check((folder / (first + ".pending")).is_file() and not (folder / (first + ".done")).exists(),
          "Only a submitted, unfinished window can be recovered this way.")
    if saved.exists():
        check(read(saved)["id"] == run_id, "Use the run ID recorded for this window.")
    limit = Decimal(w["limit_usd"])
    run, _ = receipt(client, run_id, request(first, w["last"], w["rows"]), limit, partial=True)
    check(run["buildNumber"] == w["build"], "Run and quote builds differ")
    counts = run.get("chargedEventCounts") or {}
    n = counts.get("filing")
    check(type(n) is int and 0 < n <= w["rows"] and sum(counts.values()) == n,
          "No matching positive filing count. Check the final charges in Apify.")
    active = Decimal(str(run["options"]["maxTotalChargeUsd"]))
    check(n < w["rows"] or run["status"] != "SUCCEEDED" or active < limit
          or run.get("statusMessage") != completion(w), "This looks complete. Use collect without --partial.")
    # Put both files outside the normal input glob and keep earlier copies if a run changes.
    key = f"{first}-{run_id}-{n}"
    parent = folder / "partial"
    parent.mkdir(exist_ok=True)
    target = parent / key
    with TemporaryDirectory(dir=parent) as temp:
        staged = Path(temp) / "snapshot"
        staged.mkdir()
        data = staged / "rows.jsonl"
        download(client, run, first, w["last"], n, data)
        note = {"complete": False, "first": first, "last": w["last"], "run": run_id,
                "build": w["build"], "status": run["status"], "quoted_rows": w["rows"],
                "recovered_rows": n, "requested_limit_usd": str(limit), "effective_limit_usd": str(active),
                "sha256": digest(data), "file": f"partial/{key}/rows.jsonl",
                "warning": "For inspection only. Coverage is unverified. No order was started or marked complete."}
        save_once(staged / "receipt.json", note)
        if target.exists():
            check(read(target / "receipt.json") == note and digest(target / "rows.jsonl") == note["sha256"],
                  "Existing recovery differs. Keep it and review the run in Apify.")
        else:
            staged.rename(target)
    return note


def execute(client, folder, maximum=None, attach=None):
    """Without a maximum this only collects known runs. A repeat in the same folder never replaces a run."""
    order = plan(folder)
    if maximum is not None:
        check(Decimal(order["combined_limits_usd"]) <= dollars(maximum),
              "Combined per-run limits exceed the approved total. No order submitted.")
    targets = [w for w in order["windows"] if w["rows"]]
    approval = folder / "approved.json"
    if approval.exists():
        check(read(approval) == order, "Approved windows changed. Keep the original quotes and receipts together.")
    verify_receipts(folder, targets, approval.exists(), attach)
    if maximum is not None:
        # Re-read the actual quote for each outstanding window before starting any payment.
        for w, record in zip(order["windows"], read(folder / "quotes.json")["records"]):
            if not w["rows"] or (folder / (w["first"] + ".pending")).exists():
                continue
            body = request(w["first"], w["last"])
            run, store = receipt(client, record["run"], body, Decimal("0"))
            original = line(w["first"], w["last"], run["buildNumber"], store.get_record("ESTIMATE")["value"])
            check(original == w, "Downloaded count differs from the Apify quote")
        if targets and not approval.exists():
            save_once(approval, order)
    if attach:
        key, rid = attach
        check(key in {w["first"] for w in targets}, "Use the first date of the pending window")
        pending = folder / (key + ".pending")
        check(pending.exists(), "No pending window with that date")
        w = next(w for w in targets if w["first"] == key)
        check(read(pending) == w, "The pending entry and current quote differ")
        run, _ = receipt(client, rid, request(key, w["last"], w["rows"]), Decimal(w["limit_usd"]))
        check(run["buildNumber"] == w["build"], "Build mismatch")
        save_once(folder / (key + ".run"), {"id": identity(rid)})
    files, sizes, missing = [], [], []
    for w in targets:
        key = w["first"]
        pending = folder / (key + ".pending")
        saved = folder / (key + ".run")
        final = folder / (key + ".jsonl")
        done = folder / (key + ".done")
        if pending.exists():
            check(read(pending) == w, "The order folder no longer matches its original quote")
            check(saved.exists(), f"Check Apify for a run starting on {key}. Attach the run ID before proceeding.")
        else:
            check(not any(f.exists() for f in (saved, final, done)), "An order receipt is missing. Check the original folder.")
            if maximum is None:
                missing.append(key)
                continue
            save_once(pending, w)
            rid = submit(client, request(key, w["last"], w["rows"]), Decimal(w["limit_usd"]), w["build"])
            save_once(saved, {"id": rid})
        rid = identity(read(saved)["id"])
        if done.exists():
            record = read(done)
            check(record["run"] == rid, "Receipt run ID changed")
            if not final.is_file() or digest(final) != record["sha256"]:
                deliver(client, w, rid, final)
                check(digest(final) == record["sha256"], "Downloaded contents changed. Review this run before continuing.")
        else:
            try:
                deliver(client, w, rid, final)
            except OrderError as error:
                raise OrderError(f"{error} Check run {rid} in Console. To inspect an incomplete run, "
                                 f"use collect in this folder with --partial {key} {rid}.") from None
            save_once(done, {"run":rid, "sha256":digest(final)})
        files.append(final)
        sizes.append(w["rows"])
    with closing(sqlite3.connect(folder / "announcements.sqlite")) as db:
        stats = load(db, files, sizes)
    return {"downloaded_rows":sum(sizes), "unstarted_windows":missing, "database":stats}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="action", required=True)
    for name in ("preview", "quote", "show", "buy", "collect"):
        sub = cmd.add_parser(name)
        if name != "preview":
            sub.add_argument("folder", type=Path)
        if name in ("preview", "quote"):
            sub.add_argument("first")
            sub.add_argument("last")
        if name == "buy":
            sub.add_argument("--max-total-usd", required=True)
        if name == "collect":
            recovery = sub.add_mutually_exclusive_group()
            recovery.add_argument("--attach", nargs=2, metavar=("FIRST_DATE", "RUN_ID"))
            recovery.add_argument("--partial", nargs=2, metavar=("FIRST_DATE", "RUN_ID"),
                                  help="Save an incomplete run separately for inspection, without starting any runs.")
    args = parser.parse_args()
    try:
        if args.action == "preview":
            result = [request(a, b) for a, b in windows(args.first, args.last)]
        elif args.action == "show":
            result = plan(args.folder)
        else:
            from apify_client import ApifyClient
            check(os.environ.get("APIFY_TOKEN"), "Set APIFY_TOKEN in the environment. Never put it in the command.")
            client = ApifyClient(os.environ["APIFY_TOKEN"], max_retries=0)
            if args.action == "quote":
                result = quote(client, args.folder, args.first, args.last)
            elif args.action == "collect":
                result = (recover_partial(client, args.folder, *args.partial) if args.partial
                          else execute(client, args.folder, attach=args.attach))
            else:
                result = execute(client, args.folder, maximum=args.max_total_usd)
    except OrderError as error:
        parser.exit(1, f"Stopped. {error}\n")
    except FileExistsError:
        parser.exit(1, "Stopped. A folder or receipt already exists. Keep the files and check the order before retrying.\n")
    except Exception:
        # Do not echo request details, credentials, responses or private paths.
        parser.exit(1, "Stopped. Check the folder, client installation and Apify Console. Keep the folder and use collect before retrying.\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
