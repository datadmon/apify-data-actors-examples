// Company Domain Finder - company names to official domains and websites with a confidence score, the LinkedIn company page, social links, logo and alternatives; domains to LinkedIn and social links
// Actor: https://apify.com/data_daemon/company-domain-finder  (id roygup1whhOGJLYtw)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "companyNames": [
        "Stripe",
        "Siemens",
        "Tata Consultancy Services"
    ],
    "verifyWebsite": true
};

const run = await client.actor('data_daemon/company-domain-finder').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
