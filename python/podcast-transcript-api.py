"""Podcast Transcript API - podcast transcripts from a show name, an Apple Podcasts or Spotify link, an RSS feed or an audio/video file link: full text, timestamps, SRT and episode details
Actor: https://apify.com/data_daemon/podcast-transcript-api  (id UsQxoKWkJ1eolxgIU)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'podcasts': ['https://podcasts.apple.com/us/podcast/up-first-from-npr/id1222114325'],
    'episodesPerPodcast': 1,
    'maxMinutesPerEpisode': 5,
}

run = client.actor("data_daemon/podcast-transcript-api").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
