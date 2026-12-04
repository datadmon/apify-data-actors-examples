// SpyFu Scraper - SpyFu's SEO and Google Ads estimates for a list of domains, one row per domain: organic keywords, clicks and value, paid keywords, estimated monthly ad budget, competitors, and monthly history in the full report
// Actor: https://apify.com/data_daemon/spyfu-seo-ppc-scraper  (id gX884VVsAaAkEctN7)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "domains": [
        "shopify.com",
        "hubspot.com",
        "apify.com"
    ],
    "mode": "overview",
    "countryCode": "US"
};

const run = await client.actor('data_daemon/spyfu-seo-ppc-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
