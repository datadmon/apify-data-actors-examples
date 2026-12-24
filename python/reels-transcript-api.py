"""Instagram Reels Transcript - transcripts of public Instagram Reels, TikTok and Facebook videos from links or an Apify scraper dataset: text, timestamped segments, SRT and the opening hook
Actor: https://apify.com/data_daemon/reels-transcript-api  (id Zpprp0eeERPVFu2gB)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'urls': [   'https://www.instagram.com/reel/DgSGcWtg4Tx/',
        'https://www.facebook.com/reel/2186194275652189',
        'https://www.tiktok.com/@hubspot/video/7711812480355405070'],
    'maxItems': 10,
}

run = client.actor("data_daemon/reels-transcript-api").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
