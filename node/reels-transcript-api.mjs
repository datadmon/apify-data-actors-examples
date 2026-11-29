// Instagram Reels Transcript - transcripts of public Instagram Reels, TikTok and Facebook videos from links or an Apify scraper dataset: text, timestamped segments, SRT and the opening hook
// Actor: https://apify.com/data_daemon/reels-transcript-api  (id Zpprp0eeERPVFu2gB)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "urls": [
        "https://www.instagram.com/reel/DgSGcWtg4Tx/",
        "https://www.facebook.com/reel/2186194275652189",
        "https://www.tiktok.com/@hubspot/video/7711812480355405070"
    ],
    "maxItems": 10
};

const run = await client.actor('data_daemon/reels-transcript-api').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
