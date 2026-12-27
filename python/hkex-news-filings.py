"""HKEX News: Announcements, Director Dealings & CCASS (Hong Kong) - Hong Kong Exchange data: HKEXnews announcements with category, title and document link; director and substantial-shareholder dealings (disclosure of interests) with shares, average price and holding afterwards; CCASS shareholding by participant
Actor: https://apify.com/data_daemon/hkex-news-filings  (id qtn4fSQcCZUvhUjW3)
Python 3.11+     python -m pip install "apify-client>=3.6.1,<4"
Run with no arguments to see the input offline. Set APIFY_TOKEN for the next two commands.
python hkex-news-filings.py --buy USD_LIMIT    Paid order. The USD limit applies to this run.
python hkex-news-filings.py --read RUN_ID      Read an existing run without ordering again.
"""
import json
import os
import re
import sys
from decimal import Decimal

run_input = {
    'reports': ['announcements', 'directorDealings'],
    'stockCodes': ['00700', '00005', '09988'],
    'daysBack': 30,
    'maxItems': 100,
}


def main():
    args = sys.argv[1:]
    if not args:
        print(json.dumps(run_input, indent=2, ensure_ascii=False))
        print("Preview only. Paid order. The USD limit applies to this run. Use --buy USD_LIMIT or --read RUN_ID.")
        return
    if len(args) != 2:
        raise SystemExit("Use --buy USD_LIMIT or --read RUN_ID")
    mode, value = args
    if mode == "--buy" and re.fullmatch(r"[0-9]+(?:[.][0-9]{1,2})?", value) and Decimal(value) > 0:
        limit = Decimal(value)
    elif mode == "--read" and re.fullmatch(r"[A-Za-z0-9]{17}", value):
        run_id = value
    else:
        raise SystemExit("Use --buy with a positive USD limit in whole cents, or --read with a run ID")

    if not os.environ.get("APIFY_TOKEN"):
        raise SystemExit("Set APIFY_TOKEN first")
    from apify_client import ApifyClient

    # The first request can succeed even if its response is lost.
    client = ApifyClient(os.environ["APIFY_TOKEN"], max_retries=0)
    if mode == "--buy":
        try:
            run_id = client.actor("data_daemon/hkex-news-filings").start(
                run_input=run_input, max_total_charge_usd=limit
            ).id
        except Exception:
            raise SystemExit("No run ID received. Check Runs in Apify Console before ordering again.") from None
        print("Run ID", run_id, flush=True)
        print("If interrupted, use --read", run_id, flush=True)

    run = client.run(run_id).wait_for_finish()
    if not run or run.act_id != "qtn4fSQcCZUvhUjW3" or run.status != "SUCCEEDED":
        raise SystemExit("Check the Actor, run status and any partial results in Apify Console.")
    print(run.status, run.status_message or "")
    count = 0
    for count, item in enumerate(client.dataset(run.default_dataset_id).iterate_items(), start=1):
        if count == 1:
            print(json.dumps(item, indent=2, ensure_ascii=False))
    print(count, "records")


if __name__ == "__main__":
    main()
