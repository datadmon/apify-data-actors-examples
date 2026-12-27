"""Call an Actor with Python 3.10+ and the standard library. Set APIFY_TOKEN for API access.

    python run_sync.py data_daemon/iimjobs-jobs-scraper '{"queries":["product manager"],"postedWithinDays":7,"maxJobs":20}' --buy 0.11
    python run_sync.py data_daemon/india-ipo-tracker '{"reports":["currentIpos"],"maxItems":20}' --buy 0.10 --csv
    python run_sync.py --read RUN_ID

Each --buy starts a paid order. Add --async to get a run ID before waiting for JSON.
Check Runs in Apify Console after a lost reply. Use --read to download the same order as JSON.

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
import http.client
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.apify.com/v2"
LOST = "Check Runs in Apify Console before paying again. Use --read RUN_ID for the existing order."
FEEDS = {"data_daemon~india-jobs-feed", "4i5PwMsrMLQ4GCFxH", "data_daemon~india-jobs-mcp", "0mCza1qIWqj6fu3uj"}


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


def read_run(run_id: str, poll_secs: int = 10) -> list[dict]:
    """Wait for an existing run and read every visible item using GET requests only."""
    if not re.fullmatch(r"[A-Za-z0-9]{17}", run_id):
        raise ValueError("Use the run ID from Apify Console")
    while True:
        raw, _ = _request(f"{API}/actor-runs/{run_id}")
        try:
            run = json.loads(raw)["data"]
            if not isinstance(run, dict) or run.get("id") != run_id or not isinstance(run.get("status"), str):
                raise ValueError
        except (KeyError, ValueError, TypeError):
            raise RuntimeError("Unexpected run response. Retry --read with the same ID.") from None
        if run["status"] == "SUCCEEDED":
            break
        if run["status"] not in {"READY", "RUNNING", "ABORTING", "TIMING-OUT"}:
            raise RuntimeError(f"Run {run_id} ended with {run['status']}. Inspect any partial delivery in Console.")
        time.sleep(poll_secs)
    if run.get("statusMessage"):
        print(run["statusMessage"], file=sys.stderr)
    dataset = run.get("defaultDatasetId")
    if not isinstance(dataset, str) or not re.fullmatch(r"[A-Za-z0-9]{17}", dataset):
        raise RuntimeError("No dataset ID. Check this run in Console.")
    items, offset, total = [], 0, None
    while True:
        # Preserve empty positions when paging. clean=1 can shorten a page before the end.
        raw, headers = _request(f"{API}/datasets/{dataset}/items?skipHidden=1&skipEmpty=0&limit=1000&offset={offset}")
        try:
            page = json.loads(raw)
            if not isinstance(page, list) or not all(isinstance(row, dict) for row in page):
                raise ValueError
            position = int(headers["X-Apify-Pagination-Offset"])
            current = int(headers["X-Apify-Pagination-Total"])
        except (ValueError, KeyError, TypeError):
            raise RuntimeError("Unexpected dataset page. Retry --read with the same ID.") from None
        if total is None:
            total = current
        if position != offset or current != total or offset + len(page) > total or (not page and offset < total):
            raise RuntimeError("Incomplete or changed dataset. Retry --read with the same ID.")
        items.extend(row for row in page if row)
        offset += len(page)
        if offset == total:
            return items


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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--async", dest="background", action="store_true")
    mode.add_argument("--csv", action="store_true")
    args = parser.parse_args()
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
    except (ValueError, RuntimeError, TimeoutError) as error:
        sys.exit(str(error))
