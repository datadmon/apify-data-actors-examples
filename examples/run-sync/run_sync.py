"""Call an Actor with Python 3.10+ and the standard library. Set APIFY_TOKEN for API access.

    python run_sync.py data_daemon/iimjobs-jobs-scraper '{"queries":["product manager"],"postedWithinDays":7,"maxJobs":20}' --buy 0.11
    python run_sync.py data_daemon/india-ipo-tracker '{"reports":["currentIpos"],"maxItems":20}' --buy 0.10 --csv
    python run_sync.py --read RUN_ID
    python run_sync.py --read-quote RUN_ID
    python run_sync.py --read RUN_ID --save my-export
    python run_sync.py --recover RUN_ID --save stopped-export

Each --buy starts a paid order. Add --async to get a run ID before waiting for JSON.
Check Runs in Apify Console after a lost reply. Use --read to download the same order as JSON.
Add --save to resume a large JSONL file in its own folder. Use --recover only for a stopped or failed run.
Use --read-quote for a completed estimate. It only reads the existing run and quote.

Actor ids (either form works in the URL; a slash in the name becomes a tilde):
    data_daemon/iimjobs-jobs-scraper          fEBnL9mUQr81TGuh4
    data_daemon/hirist-jobs-scraper           z2fAtS4KgvaqkK85b
    data_daemon/oracle-hcm-jobs-scraper       ADeJJ5VJCcUqYI87X
    data_daemon/india-ipo-tracker             Q8tYzzX5YLgPLbQu4
    data_daemon/tickertape-stocks-scraper     LjrpONBpsSkqWrHs5
    data_daemon/dubai-property-transactions   fSoMCyHMdU0YHp4kk
    data_daemon/uk-gazette-insolvency-notices 4We8IBpLtJp6OkQd8
    data_daemon/foundit-jobs-scraper          UdAJvB5H72gNbfQfM
    data_daemon/instahyre-jobs-scraper        GMe0nzJEhMj9PV8Mb
    data_daemon/luma-events-scraper           51GnTTp3L9zzrKcb7
"""
import argparse
from contextlib import contextmanager
import hashlib
import http.client
import json
import math
import os
from pathlib import Path
import re
import tempfile
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.apify.com/v2"
LOST = "Check Runs in Apify Console before paying again. Use --read RUN_ID for the existing order."
FEEDS = {"data_daemon~india-jobs-feed", "4i5PwMsrMLQ4GCFxH", "data_daemon~india-jobs-mcp", "0mCza1qIWqj6fu3uj"}
QUOTE_KEYS = {
    "fSoMCyHMdU0YHp4kk": "ESTIMATE",       # Dubai transactions
    "sWQ0zNlAEiVGQhnkG": "ESTIMATE",       # Dubai rents
    "kekPVFHgEf84zp1O2": "ESTIMATE.json",  # Abu Dhabi sales
    "bz1o67CgrEVmAS16O": "ESTIMATE",       # US county auctions
    "eSClXUsJuOu5RdzmW": "ESTIMATE",       # NSE filings
    "exAkYmXl5W8aoBart": "ESTIMATE",       # Saudi Etimad tenders
}


def _url(actor, method, params, max_total_charge_usd):
    name = actor.replace("/", "~")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+(?:~[A-Za-z0-9_.-]+)?", name) or name in (".", ".."):
        raise ValueError("Expected an Actor ID or owner/name")
    if max_total_charge_usd is not None:
        if name.lower() in {x.lower() for x in FEEDS}:
            raise ValueError("Board charges need separate limits. Use the India Jobs Feed example.")
        amount = str(max_total_charge_usd)
        if not re.fullmatch(r"[0-9]+(?:[.][0-9]+)?", amount) or not 0 < float(amount) < math.inf:
            raise ValueError("Enter a positive maximum cost in USD")
        params["maxTotalChargeUsd"] = amount
    query = urllib.parse.urlencode(params)
    return f"{API}/acts/{name}/{method}" + ("?" + query if query else "")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def _request(url, body=None, timeout=60):
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise ValueError("Set APIFY_TOKEN first")
    if body is not None and not isinstance(body, dict):
        raise ValueError("Actor input must be a JSON object")
    raw = None if body is None else json.dumps(body, allow_nan=False).encode()
    req = urllib.request.Request(url, data=raw, headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json"
    })
    try:
        with urllib.request.build_opener(_NoRedirect).open(req, timeout=timeout) as response:
            return response.read(), response.headers
    except urllib.error.HTTPError as error:
        if error.code == 408 and raw is not None:
            raise TimeoutError(f"Request timed out. {LOST}") from None
        hint = LOST if raw is not None else "Check access to this run and retry the read."
        raise RuntimeError(f"HTTP {error.code}. {hint}") from None
    except (OSError, http.client.HTTPException) as error:
        hint = LOST if raw is not None else "Retry the read with the same run ID."
        raise RuntimeError(f"{type(error).__name__}. {hint}") from None


def run_sync(actor: str, run_input: dict, fmt: str = "json", fields: list[str] | None = None,
             timeout_secs: int = 300, *, max_total_charge_usd=None):
    """One POST. Returns JSON data, XLSX bytes or text. The server waits up to 300 seconds."""
    if not isinstance(run_input, dict) or fmt not in {"json", "jsonl", "csv", "xlsx", "xml", "rss", "html"}:
        raise ValueError("Check the input object and format")
    params = {"clean": "1", "format": fmt}
    if fields:
        params["fields"] = ",".join(fields)
    url = _url(actor, "run-sync-get-dataset-items", params, max_total_charge_usd)
    raw, _ = _request(url, run_input, timeout_secs + 30)
    if fmt == "xlsx":
        return raw
    try:
        text = raw.decode("utf-8-sig")
        result = json.loads(text) if fmt == "json" else text
    except (UnicodeError, ValueError):
        raise RuntimeError(f"Unreadable response. {LOST}") from None
    if fmt == "json" and not isinstance(result, list):
        raise RuntimeError(f"Expected a list of items. {LOST}")
    return result


def _ended(run_id, poll_secs, recover, *, quote=False):
    if not isinstance(run_id, str) or not re.fullmatch(r"[A-Za-z0-9]{17}", run_id):
        raise ValueError("Use the run ID from Apify Console")
    while True:
        raw, _ = _request(f"{API}/actor-runs/{run_id}")
        try:
            run = json.loads(raw)["data"]
            if not isinstance(run, dict) or run.get("id") != run_id or not isinstance(run.get("status"), str):
                raise ValueError
        except (KeyError, ValueError, TypeError):
            raise RuntimeError("Unexpected run response. Retry the read with the same ID.") from None
        if run["status"] not in {"READY", "RUNNING", "ABORTING", "TIMING-OUT"}:
            break
        time.sleep(poll_secs)
    if quote:
        if run["status"] != "SUCCEEDED":
            raise RuntimeError(f"Run {run_id} ended with {run['status']}. Check the quote in Console.")
        return run
    if run["status"] == "SUCCEEDED":
        if recover:
            raise RuntimeError("This run succeeded. Use --read and check its status message for delivery limits.")
    elif not recover or run["status"] not in {"FAILED", "ABORTED", "TIMED-OUT"}:
        raise RuntimeError(f"Run {run_id} ended with {run['status']}. Use --recover RUN_ID --save FOLDER for partial rows.")
    if run.get("statusMessage"):
        print(run["statusMessage"], file=sys.stderr)
    dataset = run.get("defaultDatasetId")
    if not isinstance(dataset, str) or not re.fullmatch(r"[A-Za-z0-9]{17}", dataset):
        raise RuntimeError("No dataset ID. Check this run in Console.")
    return run


def _pages(dataset, offset=0, total=None):
    while total is None or offset < total:
        # Count all positions, even when the corresponding record has no visible fields.
        raw, headers = _request(f"{API}/datasets/{dataset}/items?skipHidden=1&skipEmpty=0&limit=1000&offset={offset}")
        try:
            page = json.loads(raw)
            if not isinstance(page, list) or not all(isinstance(row, dict) for row in page):
                raise ValueError
            position = int(headers["X-Apify-Pagination-Offset"])
            current = int(headers["X-Apify-Pagination-Total"])
            if int(headers.get("X-Apify-Pagination-Count", len(page))) != len(page):
                raise ValueError
        except (ValueError, KeyError, TypeError):
            raise RuntimeError("Unexpected dataset page. Retry the read with the same ID.") from None
        if total is None:
            total = current
        if position != offset or current != total or offset + len(page) > total or (not page and offset < total):
            raise RuntimeError("Incomplete or changed dataset. Check the existing order in Console.")
        offset += len(page)
        yield offset, total, page


def read_quote(run_id: str, poll_secs: int = 10) -> dict:
    """Read a prior estimateOnly run. No dataset request or new order."""
    run = _ended(run_id, poll_secs, False, quote=True)
    actor = run.get("actId")
    if not isinstance(actor, str) or actor not in QUOTE_KEYS:
        raise ValueError("Use a quote run for Dubai sales or rents, Abu Dhabi, US county auctions, NSE or Etimad.")
    store = run.get("defaultKeyValueStoreId")
    if not isinstance(store, str) or not re.fullmatch(r"[A-Za-z0-9]{17}", store):
        raise RuntimeError("No key-value store ID. Check the quote in Console.")
    key = QUOTE_KEYS[actor]
    raw, _ = _request(f"{API}/key-value-stores/{store}/records/{key}")
    try:
        quote = json.loads(raw)
        stamp = "checkedAt" if key == "ESTIMATE.json" else "countedAt"
        if not isinstance(quote, dict) or not isinstance(quote.get(stamp), str) or not quote[stamp].strip():
            raise ValueError
    except (UnicodeError, ValueError):
        raise RuntimeError(f"Unexpected {key} record. Check the quote run in Console.") from None
    if quote.get("complete") is False or quote.get("available") is False:
        print("Incomplete or unavailable quote. Check the warnings before ordering.", file=sys.stderr)
    return quote


def read_run(run_id: str, poll_secs: int = 10) -> list[dict]:
    """Wait for an existing run and read every visible item using GET requests only."""
    run = _ended(run_id, poll_secs, False)
    return [row for _, _, page in _pages(run["defaultDatasetId"]) for row in page if row]


def _source(run):
    dataset = run["defaultDatasetId"]
    raw, _ = _request(f"{API}/datasets/{dataset}")
    try:
        meta = json.loads(raw)["data"]
        if (not isinstance(meta, dict) or meta.get("id") != dataset
                or meta.get("actRunId") not in (None, run["id"]) or type(meta["itemCount"]) is not int
                or meta["itemCount"] < 0 or not isinstance(meta["modifiedAt"], str) or not meta["modifiedAt"]):
            raise ValueError
    except (ValueError, KeyError, TypeError):
        raise RuntimeError("Cannot verify the dataset for this run. Check access and retry.") from None
    return dict(datasetId=dataset, status=run["status"], finishedAt=run.get("finishedAt"),
                modifiedAt=meta["modifiedAt"]), meta["itemCount"]


@contextmanager
def _locked(folder):
    folder.mkdir(mode=0o700, exist_ok=True)
    if folder.is_symlink() or any(f.is_symlink() for f in folder.iterdir()):
        raise ValueError("Use a dedicated local folder without symbolic links.")
    if not (folder / "download.json").exists() and any(
            f.name != ".download.lock" and not f.name.startswith(".checkpoint-") for f in folder.iterdir()):
        raise ValueError("Use a new empty folder or this order's previous folder.")
    # The OS releases the lock if the reader stops, including on a hard crash.
    with (folder / ".download.lock").open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise RuntimeError("Cannot lock this folder. Check for another download.") from None
        yield


def _stamp(memo):
    # The file checksum alone would not detect an accidental change to the next page offset.
    fields = {key: value for key, value in memo.items() if key != "receiptSha256"}
    return hashlib.sha256(json.dumps(fields, sort_keys=True).encode()).hexdigest()


def _record(path, memo):
    memo["receiptSha256"] = _stamp(memo)
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".checkpoint-", delete=False) as tmp:
        tmp.write((json.dumps(memo, indent=2) + "\n").encode())
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, path)


def _verify(path, memo, *, exact):
    digest = hashlib.sha256()
    n = memo["bytes"]
    if path.exists():
        if not path.is_file() or path.stat().st_nlink != 1:
            raise ValueError("Expected a regular file dedicated to this download.")
        with path.open("rb") as f:
            while n > 0 and (block := f.read(min(n, 1024 * 1024))):
                digest.update(block)
                n -= len(block)
            if exact and f.read(1):
                raise ValueError("The saved file has changed. Keep it and use a new folder.")
    if n or digest.hexdigest() != memo["sha256"]:
        raise ValueError("Missing or changed saved data. Keep this folder and use a new one.")
    return digest


def save_run(run_id, folder, *, recover=False, poll_secs=10):
    """Save one run as UTF-8 JSON Lines. Continue a stopped download with the same ID and folder."""
    folder = Path(folder)
    if not isinstance(run_id, str) or not re.fullmatch(r"[A-Za-z0-9]{17}", run_id):
        raise ValueError("Use the run ID from Apify Console")
    target = folder / ("partial.jsonl" if recover else "items.jsonl")
    part, receipt = folder / "items.part", folder / "download.json"
    identity = dict(version=1, runId=run_id, file=target.name)
    with _locked(folder):
        allowed = {target.name, part.name, receipt.name, ".download.lock"}
        if any(f.name not in allowed and not f.name.startswith(".checkpoint-") for f in folder.iterdir()):
            raise ValueError("Use a new empty folder or this order's previous folder.")
        if receipt.exists():
            memo = json.loads(receipt.read_bytes())
            if (not isinstance(memo, dict) or not identity.items() <= memo.items()
                    or memo.get("receiptSha256") != _stamp(memo)
                    or not {"datasetId", "status", "finishedAt", "modifiedAt", "sha256", "total", "verified"} <= memo.keys()
                    or not all(type(memo.get(k)) is int and memo[k] >= 0 for k in ("saved", "offset", "bytes"))
                    or memo["saved"] > memo["offset"] or type(memo["verified"]) is not bool
                    or (memo["total"] is None and memo["offset"] != 0)
                    or (memo["total"] is not None and (type(memo["total"]) is not int or memo["total"] < memo["offset"]))
                    or (memo["verified"] and memo["total"] != memo["offset"])):
                raise ValueError("Another order or invalid receipt. Keep this folder and use a new one.")
            if target.exists():
                if not memo["verified"] or part.exists():
                    raise ValueError("Unexpected output file. Use a new folder.")
                _verify(target, memo, exact=True)
                return memo
            digest = _verify(part, memo, exact=memo["verified"])
            if memo["verified"]:
                part.rename(target)
                return memo
        else:
            if target.exists() or part.exists():
                raise ValueError("This path already contains data. Use a new folder.")
            digest = hashlib.sha256()
            memo = None

        run = _ended(run_id, poll_secs, recover)
        source, _ = _source(run)
        if memo is None:
            memo = {**identity, **source, "offset": 0, "total": None, "saved": 0, "bytes": 0,
                    "sha256": digest.hexdigest(), "verified": False}
            _record(receipt, memo)
        elif not source.items() <= memo.items():
            raise ValueError("This run or dataset has changed. Keep the previous folder and use a new one.")

        with part.open("r+b" if part.exists() else "xb") as f:
            # A process can die between a data write and the atomic checkpoint. Replay only that tail.
            f.seek(memo["bytes"])
            f.truncate()
            for offset, total, page in _pages(source["datasetId"], memo["offset"], memo["total"]):
                chunk = b"".join((json.dumps(row, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
                                  + "\n").encode("utf-8") for row in page if row)
                f.write(chunk)
                f.flush()
                os.fsync(f.fileno())
                digest.update(chunk)
                memo.update(offset=offset, total=total, bytes=f.tell(), sha256=digest.hexdigest(),
                            saved=memo["saved"] + sum(bool(row) for row in page))
                _record(receipt, memo)
        final, count = _source(run)
        if source != final or memo["total"] != count:
            raise RuntimeError("Dataset changed or its count has not settled. Retry the same command in a few seconds.")
        if target.exists():
            raise ValueError("Output appeared during this download. Use a new folder.")
        _verify(part, memo, exact=True)
        memo["verified"] = True
        _record(receipt, memo)
        part.rename(target)
        return memo


def run_async(actor: str, run_input: dict, poll_secs: int = 10, *, max_total_charge_usd=None) -> list[dict]:
    """Submit once, print the ID before waiting, then read the same run."""
    if not isinstance(run_input, dict):
        raise ValueError("Actor input must be a JSON object")
    raw, _ = _request(_url(actor, "runs", {}, max_total_charge_usd), run_input)
    try:
        run_id = json.loads(raw)["data"]["id"]
        if not isinstance(run_id, str) or not re.fullmatch(r"[A-Za-z0-9]{17}", run_id):
            raise ValueError
    except (KeyError, TypeError, ValueError):
        raise RuntimeError(f"No confirmed run ID. {LOST}") from None
    print(f"Run ID {run_id}. If interrupted, use --read {run_id}", file=sys.stderr, flush=True)
    return read_run(run_id, poll_secs)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("Actor ids")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("actor", nargs="?")
    parser.add_argument("input_json", nargs="?")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--buy", metavar="USD_LIMIT")
    action.add_argument("--read", metavar="RUN_ID")
    action.add_argument("--read-quote", metavar="RUN_ID")
    action.add_argument("--recover", metavar="RUN_ID")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--save", metavar="FOLDER", help="Save JSONL in a dedicated folder with a resumable download receipt")
    mode.add_argument("--async", dest="background", action="store_true")
    mode.add_argument("--csv", action="store_true")
    args = parser.parse_args()
    if args.read_quote is not None:
        if args.actor is not None or args.csv or args.background or args.save is not None:
            parser.error("Use --read-quote RUN_ID by itself for JSON")
        quote = read_quote(args.read_quote)
        sys.stdout.buffer.write((json.dumps(quote, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
        return
    if args.save is not None:
        if args.actor is not None or args.buy is not None or not args.save.strip():
            parser.error("Use --save FOLDER only with --read RUN_ID or --recover RUN_ID")
        receipt = save_run(args.recover if args.recover is not None else args.read, args.save,
                           recover=args.recover is not None)
        label = "Partial delivery" if args.recover is not None else "Dataset saved"
        unit = "row" if receipt["saved"] == 1 else "rows"
        print(f"{label} ({receipt['status']}). {receipt['saved']} visible {unit} in {Path(args.save) / receipt['file']}.",
              file=sys.stderr)
        print("Check the run in Console for delivery limits. Downloading the dataset does not guarantee full coverage.",
              file=sys.stderr)
        return
    if args.recover is not None:
        parser.error("Use --recover RUN_ID --save FOLDER for partial results")
    if args.read is not None:
        if args.actor is not None or args.csv or args.background:
            parser.error("Use --read RUN_ID by itself for JSON")
        items = read_run(args.read)
    else:
        if not args.actor or not args.input_json:
            parser.error("Expected owner/name, JSON input and --buy USD_LIMIT")
        body = json.loads(args.input_json)
        if args.background:
            items = run_async(args.actor, body, max_total_charge_usd=args.buy)
        else:
            items = run_sync(args.actor, body, fmt="csv" if args.csv else "json", max_total_charge_usd=args.buy)
    if args.csv:
        sys.stdout.buffer.write(items.encode("utf-8"))
    else:
        print(f"{len(items)} records", file=sys.stderr)
        sys.stdout.buffer.write((json.dumps(items, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError) as error:
        sys.exit(str(error))
