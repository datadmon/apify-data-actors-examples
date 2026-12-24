// RealForeclose & RealTaxDeed Auctions + Ohio Sheriff Sales - US county foreclosure, tax deed and sheriff sale auctions from 183 county sites in Florida, Ohio, Colorado, Arizona and New Jersey: sale day, case and parcel number, address, opening bid, judgment amount, status and sold amount
// Actor: https://apify.com/data_daemon/realforeclose-realtaxdeed-auctions  (id bz1o67CgrEVmAS16O)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "counties": [
        "Orange FL foreclosure"
    ],
    "daysBack": 0,
    "daysAhead": 7,
    "status": "upcoming",
    "maxItems": 50
};

const run = await client.actor('data_daemon/realforeclose-realtaxdeed-auctions').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
