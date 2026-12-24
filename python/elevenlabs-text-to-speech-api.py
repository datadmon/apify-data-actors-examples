"""ElevenLabs Text to Speech (own API key) - ElevenLabs text to speech with your own ElevenLabs API key: one MP3 per text, batch or dataset row; the example lists Voice Library voices, which needs no key
Actor: https://apify.com/data_daemon/elevenlabs-text-to-speech-api  (id e3VGGHkkguYjQnDlT)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'voiceSearch': 'calm narrator',
    'maxVoices': 20,
}

run = client.actor("data_daemon/elevenlabs-text-to-speech-api").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
