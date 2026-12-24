// ElevenLabs Text to Speech (own API key) - ElevenLabs text to speech with your own ElevenLabs API key: one MP3 per text, batch or dataset row; the example lists Voice Library voices, which needs no key
// Actor: https://apify.com/data_daemon/elevenlabs-text-to-speech-api  (id e3VGGHkkguYjQnDlT)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "voiceSearch": "calm narrator",
    "maxVoices": 20
};

const run = await client.actor('data_daemon/elevenlabs-text-to-speech-api').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
