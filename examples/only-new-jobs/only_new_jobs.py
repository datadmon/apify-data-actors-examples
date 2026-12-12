"""Fetch new jobs with the standard library (Python 3.9+).

    python only_new_jobs.py --days 3 --max-usd 1.01 iimjobs "product manager"
    python only_new_jobs.py --days 3 --max-usd 1.01 hirist "data engineer" "python"
    python only_new_jobs.py --max-usd 0.20 foundit "sales manager"
    python only_new_jobs.py --max-usd 0.20 instahyre "python" "golang"

Set APIFY_TOKEN in the environment. See README.md for billing and recovery.
"""
import argparse
from datetime import date, datetime, timedelta, timezone
import json
import os
import pathlib
import re
import sys
import tempfile
import urllib.request

API = "https://api.apify.com/v2"
ACTORS = {"iimjobs": "data_daemon~iimjobs-jobs-scraper", "hirist": "data_daemon~hirist-jobs-scraper",
          "foundit": "data_daemon~foundit-jobs-scraper", "instahyre": "data_daemon~instahyre-jobs-scraper"}
MONITOR_FLAGS = ("onlyNewSinceLastRun", "onlyNewJobs")
STATE_KEY_FIELDS = ("stateName", "stateKey", "monitorKey")
SKIP_LIST_FIELDS = ("skipJobIds", "excludeJobIds")


def headers():
    if not os.environ.get("APIFY_TOKEN"):
        raise ValueError("Set APIFY_TOKEN before running this example.")
    return {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}", "Content-Type": "application/json"}


def input_schema_props(actor: str) -> dict:
    req = urllib.request.Request(f"{API}/acts/{actor}/builds/default", headers=headers())
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(json.load(response)["data"]["inputSchema"])["properties"]


def fetch_new_jobs(site: str, queries: list[str], posted_within_days: int = 1, with_descriptions: bool = False,
                   state_dir: str = ".state", *, max_usd=None) -> list[dict]:
    actor = ACTORS[site]
    if type(posted_within_days) is not int or not 1 <= posted_within_days <= 365:
        raise ValueError("Use a whole number of days between 1 and 365.")
    endpoint = f"{API}/acts/{actor}/run-sync-get-dataset-items?clean=1"
    if max_usd is not None:
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", str(max_usd)) or not str(max_usd).strip("0."):
            raise ValueError("Use a positive decimal amount for --max-usd.")
        endpoint += f"&maxTotalChargeUsd={max_usd}"
    if site in ("iimjobs", "hirist") and posted_within_days == 1:
        print("Today only in India. A daily feed can miss yesterday's jobs. Consider --days 3 with --max-usd.", file=sys.stderr)

    state_path = pathlib.Path(state_dir) / f"{site}-seen.json"
    state_path.parent.mkdir(parents=True, exist_ok=True)
    saved = json.loads(state_path.read_text(encoding="utf8")) if state_path.exists() else {}
    today = datetime.now(timezone.utc).date()
    cutoff = today - timedelta(days=120)
    if not isinstance(saved, dict):
        raise ValueError("Check the local seen file before starting a paid run.")
    seen = {key: first for key, first in saved.items() if date.fromisoformat(first) >= cutoff}

    props = input_schema_props(actor)
    flag = next((key for key in MONITOR_FLAGS if key in props), None)
    skip = next((key for key in SKIP_LIST_FIELDS if key in props), None)
    if not (flag or skip):
        raise ValueError("No supported server-side duplicate filter. Stopped before starting a paid run.")
    run_input = {"queries": queries, "postedWithinDays": posted_within_days,
                 "includeDescription": with_descriptions, "maxJobsPerQuery": 200}
    if flag:
        run_input[flag] = True
        name = next((key for key in STATE_KEY_FIELDS if key in props), None)
        if name:  # Keep the earlier key so existing feeds reuse their history.
            run_input[name] = f"{site}-" + "-".join(q.replace(" ", "_") for q in sorted(queries))[:30]
    if skip and seen:
        run_input[skip] = list(seen)  # Skip overlapping jobs before billing, even across different queries.

    req = urllib.request.Request(endpoint, data=json.dumps(run_input).encode(), method="POST", headers=headers())
    try:
        with urllib.request.urlopen(req, timeout=330) as response:
            items = json.load(response)
        if not isinstance(items, list):
            raise ValueError("Expected a dataset.")
        new = []
        for job in items:
            if not isinstance(job.get("id"), (int, str)) or isinstance(job["id"], bool) or not str(job["id"]).strip():
                raise ValueError("Missing job ID.")
            key = str(job["id"]).strip()
            if key not in seen:
                seen[key] = today.isoformat()
                new.append(job)
        with tempfile.NamedTemporaryFile(mode="w", dir=state_path.parent, delete=False, encoding="utf8") as tmp:
            json.dump(seen, tmp)
        os.replace(tmp.name, state_path)
    except (OSError, ValueError, AttributeError, TypeError) as exc:
        raise RuntimeError("Check the run, its dataset and RUN-SUMMARY in Apify Console before retrying. "
                           "The run may have started or already delivered jobs.") from exc
    print(f"{len(items)} returned, {len(new)} new, {len(seen)} IDs retained. Check run limits in Console.", file=sys.stderr)
    return new


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--days", type=int, default=1, help="Posting window in days (default 1)")
    parser.add_argument("--max-usd", help="Maximum total charge for this run, e.g. 1.01")
    parser.add_argument("words", nargs="*", metavar="SITE_OR_KEYWORD")
    args = parser.parse_intermixed_args()
    site = args.words.pop(0) if args.words and args.words[0] in ACTORS else "iimjobs"
    for job in fetch_new_jobs(site, args.words or ["product manager"], args.days, max_usd=args.max_usd):
        company = (job.get("company") or {}).get("name") or "(confidential)"
        print(f"{(job.get('postedAt') or '')[:10]}  {job.get('title', '')}  |  {company}  |  "
              f"{', '.join(job.get('locations') or [])}  |  {job.get('url', '')}")
