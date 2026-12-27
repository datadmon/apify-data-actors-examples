"""India Jobs Feed - one search across ten Indian job boards (Naukri, IIMJobs, Hirist, foundit, Instahyre, Shine, Cutshort, Apna, WorkIndia, Unstop) in one schema with salary in LPA and cross-board duplicates folded
Actor: https://apify.com/data_daemon/india-jobs-feed  (id 4i5PwMsrMLQ4GCFxH)
Python 3.11+     python -m pip install "apify-client>=3.6.1,<4"
Run with no arguments to see the input offline. Set APIFY_TOKEN for the next two commands.
python india-jobs-feed.py --buy-per-board USD_LIMIT    Paid search. Limit per board across ten boards by default, plus platform usage.
python india-jobs-feed.py --read RUN_ID      Read an existing run without ordering again.
"""
import json
import os
import re
import sys
from decimal import Decimal

run_input = {
    'keywords': ['data analyst'],
    'locations': ['Bangalore'],
    'postedWithinDays': 3,
    'maxJobsPerBoard': 20,
}


def main():
    args = sys.argv[1:]
    if not args:
        print(json.dumps(run_input, indent=2, ensure_ascii=False))
        print("Preview only. Paid search. Limit per board across ten boards by default, plus platform usage. Use --buy-per-board USD_LIMIT or --read RUN_ID.")
        return
    if len(args) != 2:
        raise SystemExit("Use --buy-per-board USD_LIMIT or --read RUN_ID")
    mode, value = args
    if mode == "--buy-per-board" and re.fullmatch(r"[0-9]+(?:[.][0-9]{1,2})?", value) and Decimal(value) > 0:
        limit = Decimal(value)
    elif mode == "--read" and re.fullmatch(r"[A-Za-z0-9]{17}", value):
        run_id = value
    else:
        raise SystemExit("Use --buy-per-board with a positive USD limit in whole cents, or --read with a run ID")

    if not os.environ.get("APIFY_TOKEN"):
        raise SystemExit("Set APIFY_TOKEN first")
    from apify_client import ApifyClient

    # The first request can succeed even if its response is lost.
    client = ApifyClient(os.environ["APIFY_TOKEN"], max_retries=0)
    if mode == "--buy-per-board":
        try:
            run_id = client.actor("data_daemon/india-jobs-feed").start(
                run_input={**run_input, "maxCostPerBoardUsd": float(limit)}
            ).id
        except Exception:
            raise SystemExit("No run ID received. Check Runs in Apify Console before ordering again.") from None
        print("Run ID", run_id, flush=True)
        print("If interrupted, use --read", run_id, flush=True)

    run = client.run(run_id).wait_for_finish()
    if not run or run.act_id != "4i5PwMsrMLQ4GCFxH" or run.status != "SUCCEEDED":
        raise SystemExit("Check the Actor, run status and any partial results in Apify Console.")
    print(run.status, run.status_message or "")
    count = 0
    for count, item in enumerate(client.dataset(run.default_dataset_id).iterate_items(), start=1):
        if count == 1:
            print(json.dumps(item, indent=2, ensure_ascii=False))
    print(count, "records")


if __name__ == "__main__":
    main()
