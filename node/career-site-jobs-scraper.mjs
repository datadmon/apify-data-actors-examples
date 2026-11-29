// Career Site Jobs API - jobs from company career sites on Workday, Greenhouse, Lever, Ashby and SmartRecruiters in one schema: title, location, remote, salary range, date, full description, apply URL; cross-company search and only-new mode
// Actor: https://apify.com/data_daemon/career-site-jobs-scraper  (id 3HfhejYK8brznYLcG)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "careerSiteUrls": [
        "https://boards.greenhouse.io/airbnb",
        "https://jobs.lever.co/palantir"
    ],
    "keywords": [
        "engineer"
    ],
    "maxJobsPerSite": 50
};

const run = await client.actor('data_daemon/career-site-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
