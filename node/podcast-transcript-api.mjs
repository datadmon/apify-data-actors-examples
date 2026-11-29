// Podcast Transcript API - podcast transcripts from a show name, an Apple Podcasts or Spotify link, an RSS feed or an audio/video file link: full text, timestamps, SRT and episode details
// Actor: https://apify.com/data_daemon/podcast-transcript-api  (id UsQxoKWkJ1eolxgIU)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "podcasts": [
        "https://podcasts.apple.com/us/podcast/up-first-from-npr/id1222114325"
    ],
    "episodesPerPodcast": 1,
    "maxMinutesPerEpisode": 5
};

const run = await client.actor('data_daemon/podcast-transcript-api').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
