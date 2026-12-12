# Daemon Data - Apify actor examples

Ready-to-run **Python, Node.js, curl and n8n** examples for the [Daemon Data](https://apify.com/data_daemon) pay-per-result data actors on Apify, plus an [`AGENTS.md`](AGENTS.md) and a [Claude/agent skill](skills/daemon-data-apify-actors/SKILL.md) that describe every actor (id, when to use it, input, output fields) for AI agents and coding assistants.

Every actor reads a site's own JSON endpoints, so runs take seconds, need no proxy or login, and you pay per record returned (compute is included).

## India Jobs MCP client setup

[India Jobs MCP](https://apify.com/data_daemon/india-jobs-mcp) gives agents five tools across ten Indian boards.
Use the [tested Claude Desktop/Code, Cursor and Gemini CLI configs](mcp/india-jobs-mcp/README.md), including
Bearer-header setup and a discovery-only connection check. Board searches charge your own Apify account.

## Actors

<!-- actors:start -->
| Actor | Data | Actor ID | Examples |
|---|---|---|---|
| [Get on Board Jobs Scraper](https://apify.com/data_daemon/getonbrd-jobs-scraper) | LATAM tech jobs with monthly USD salary, full descriptions, country eligibility and persistent only-new feeds | `S9jm2Eykh93efOMpg` | [python](python/getonbrd-jobs-scraper.py) · [node](node/getonbrd-jobs-scraper.mjs) · [n8n](n8n/getonbrd-jobs-scraper.json) |
| [Welcome to the Jungle Jobs Scraper](https://apify.com/data_daemon/welcome-to-the-jungle-jobs-scraper) | France-focused public WTTJ board jobs with descriptions, company profiles and only-new feeds | `rJLnujVhP6ucdnrof` | [python](python/welcome-to-the-jungle-jobs-scraper.py) · [node](node/welcome-to-the-jungle-jobs-scraper.mjs) · [n8n](n8n/welcome-to-the-jungle-jobs-scraper.json) |
| [IIMJobs Jobs Scraper](https://apify.com/data_daemon/iimjobs-jobs-scraper) | India MBA, finance, consulting and management jobs with full descriptions | `fEBnL9mUQr81TGuh4` | [python](python/iimjobs-jobs-scraper.py) · [node](node/iimjobs-jobs-scraper.mjs) · [n8n](n8n/iimjobs-jobs-scraper.json) |
| [Hirist.tech Jobs Scraper](https://apify.com/data_daemon/hirist-jobs-scraper) | India IT and tech jobs with full descriptions, skills, salary when disclosed | `z2fAtS4KgvaqkK85b` | [python](python/hirist-jobs-scraper.py) · [node](node/hirist-jobs-scraper.mjs) · [n8n](n8n/hirist-jobs-scraper.json) |
| [Oracle HCM / Recruiting Cloud Jobs Scraper](https://apify.com/data_daemon/oracle-hcm-jobs-scraper) | every requisition on any Oracle Recruiting Cloud career site | `ADeJJ5VJCcUqYI87X` | [python](python/oracle-hcm-jobs-scraper.py) · [node](node/oracle-hcm-jobs-scraper.mjs) · [n8n](n8n/oracle-hcm-jobs-scraper.json) |
| [India IPO Tracker](https://apify.com/data_daemon/india-ipo-tracker) | live IPO GMP, QIB/NII/retail subscription, calendar, listing data | `Q8tYzzX5YLgPLbQu4` | [python](python/india-ipo-tracker.py) · [node](node/india-ipo-tracker.mjs) · [n8n](n8n/india-ipo-tracker.json) |
| [Tickertape India Stocks Scraper](https://apify.com/data_daemon/tickertape-stocks-scraper) | NSE/BSE index constituents, ratio screener, full stock profiles | `LjrpONBpsSkqWrHs5` | [python](python/tickertape-stocks-scraper.py) · [node](node/tickertape-stocks-scraper.mjs) · [n8n](n8n/tickertape-stocks-scraper.json) |
| [Dubai DLD Property Transactions](https://apify.com/data_daemon/dubai-property-transactions) | Dubai Land Department sales, mortgages and gifts with AED value and price/sqm | `fSoMCyHMdU0YHp4kk` | [python](python/dubai-property-transactions.py) · [node](node/dubai-property-transactions.mjs) · [n8n](n8n/dubai-property-transactions.json) |
| [Dubai Rent Contracts (Ejari)](https://apify.com/data_daemon/dubai-rent-contracts) | Dubai Ejari registered rent contracts from DLD open data: annual rent AED, rent/sqm, area, project, new vs renewed, lease dates | `sWQ0zNlAEiVGQhnkG` | [python](python/dubai-rent-contracts.py) · [node](node/dubai-rent-contracts.mjs) · [n8n](n8n/dubai-rent-contracts.json) |
| [Jobgether Scraper (remote jobs)](https://apify.com/data_daemon/jobgether-jobs-scraper) | Jobgether remote jobs: company, the countries or regions a job is open to, employment type, seniority, salary when shown, skills, posting time and the employer's apply link; full description on request; only-new feed | `oQDt3G0SuaslWyJec` | [python](python/jobgether-jobs-scraper.py) · [node](node/jobgether-jobs-scraper.mjs) · [n8n](n8n/jobgether-jobs-scraper.json) |
| [HKEX News: Announcements, Director Dealings & CCASS (Hong Kong)](https://apify.com/data_daemon/hkex-news-filings) | Hong Kong Exchange data: HKEXnews announcements with category, title and document link; director and substantial-shareholder dealings (disclosure of interests) with shares, average price and holding afterwards; CCASS shareholding by participant | `qtn4fSQcCZUvhUjW3` | [python](python/hkex-news-filings.py) · [node](node/hkex-news-filings.mjs) · [n8n](n8n/hkex-news-filings.json) |
| [Abu Dhabi Property Transactions (ADREC sold prices)](https://apify.com/data_daemon/abu-dhabi-property-transactions) | Abu Dhabi property sales from ADREC market data since 2019: AED price, price per sqm, sold area, municipality, district, community, project, property type, bedrooms, off-plan or ready, primary or resale | `kekPVFHgEf84zp1O2` | [python](python/abu-dhabi-property-transactions.py) · [node](node/abu-dhabi-property-transactions.mjs) · [n8n](n8n/abu-dhabi-property-transactions.json) |
| [Dubai Real Estate Projects (DLD register)](https://apify.com/data_daemon/dubai-real-estate-projects) | every project registered with the Dubai Land Department: developer, status, declared value, escrow account, % completed, units, area, approval and completion dates; plus the registered-developers list | `hWi68uNKaalGylgiP` | [python](python/dubai-real-estate-projects.py) · [node](node/dubai-real-estate-projects.mjs) · [n8n](n8n/dubai-real-estate-projects.json) |
| [Saudi Etimad Tenders (government tenders & awards)](https://apify.com/data_daemon/saudi-etimad-tenders) | Saudi government tenders from the Etimad portal: agency, type, activity, region, Gregorian and Hijri deadlines, document fee, status; detail pages add purpose, contract duration and award results (bidders, winning supplier, amount) | `exAkYmXl5W8aoBart` | [python](python/saudi-etimad-tenders.py) · [node](node/saudi-etimad-tenders.mjs) · [n8n](n8n/saudi-etimad-tenders.json) |
| [NSE Corporate Announcements & Filings (India)](https://apify.com/data_daemon/nse-corporate-announcements) | NSE India corporate filings: announcements with category, summary and PDF link, corporate actions with ex-dates, board meetings, bulk and block deals, credit ratings, shareholding patterns and IPO offer documents | `eSClXUsJuOu5RdzmW` | [python](python/nse-corporate-announcements.py) · [node](node/nse-corporate-announcements.mjs) · [n8n](n8n/nse-corporate-announcements.json) |
| [BSE Corporate Announcements & Filings (India)](https://apify.com/data_daemon/bse-corporate-announcements) | BSE India corporate filings: announcements with category, summary and PDF link, corporate actions with ex-dates, board meetings, the results calendar and bulk and block deals | `86mVYH25XQi6IcJn7` | [python](python/bse-corporate-announcements.py) · [node](node/bse-corporate-announcements.mjs) · [n8n](n8n/bse-corporate-announcements.json) |
| [ChatGPT Product Feed Generator (Business Hub CSV / JSONL)](https://apify.com/data_daemon/chatgpt-product-feed-generator) | OpenAI product feed for ChatGPT Business Hub built from a Google Merchant feed, a WooCommerce store or schema.org product pages, with every row checked against the spec | `6cuh8ouL5WfAtpXi1` | [python](python/chatgpt-product-feed-generator.py) · [node](node/chatgpt-product-feed-generator.mjs) · [n8n](n8n/chatgpt-product-feed-generator.json) |
| [India Company Data API (MCA): CIN Lookup, Directors & Email](https://apify.com/data_daemon/india-company-data) | Indian companies by CIN or name from the MCA register: status, capital, registered office, company email, directors with DIN; watchlist mode for changes | `z0EYyFoqRpeqe0qMa` | [python](python/india-company-data.py) · [node](node/india-company-data.mjs) · [n8n](n8n/india-company-data.json) |
| [UK Gazette Insolvency Notices](https://apify.com/data_daemon/uk-gazette-insolvency-notices) | winding-up petitions, administrations, liquidations from The Gazette | `4We8IBpLtJp6OkQd8` | [python](python/uk-gazette-insolvency-notices.py) · [node](node/uk-gazette-insolvency-notices.mjs) · [n8n](n8n/uk-gazette-insolvency-notices.json) |
| [Foundit (Monster India) Jobs Scraper](https://apify.com/data_daemon/foundit-jobs-scraper) | foundit.in jobs by keyword, city, experience and freshness, full descriptions included | `UdAJvB5H72gNbfQfM` | [python](python/foundit-jobs-scraper.py) · [node](node/foundit-jobs-scraper.mjs) · [n8n](n8n/foundit-jobs-scraper.json) |
| [Instahyre Jobs Scraper](https://apify.com/data_daemon/instahyre-jobs-scraper) | India tech jobs from product companies and startups by skill, city, experience and company size, full descriptions included | `GMe0nzJEhMj9PV8Mb` | [python](python/instahyre-jobs-scraper.py) · [node](node/instahyre-jobs-scraper.mjs) · [n8n](n8n/instahyre-jobs-scraper.json) |
| [Luma Events Scraper](https://apify.com/data_daemon/luma-events-scraper) | lu.ma events by city, category, keyword or calendar: dates, venue, tickets, hosts | `51GnTTp3L9zzrKcb7` | [python](python/luma-events-scraper.py) · [node](node/luma-events-scraper.mjs) · [n8n](n8n/luma-events-scraper.json) |
| [Apna Jobs Scraper](https://apify.com/data_daemon/apna-jobs-scraper) | Apna (apna.co) India jobs with salary, locality, department, work mode and full descriptions; full-board export | `B2p841zTWw3MlLWxy` | [python](python/apna-jobs-scraper.py) · [node](node/apna-jobs-scraper.mjs) · [n8n](n8n/apna-jobs-scraper.json) |
| [Shine Jobs Scraper](https://apify.com/data_daemon/shine-jobs-scraper) | Shine.com India jobs by keyword and city with full descriptions, salary range, experience, skills and industry | `q1hOetk2h2sebleR2` | [python](python/shine-jobs-scraper.py) · [node](node/shine-jobs-scraper.mjs) · [n8n](n8n/shine-jobs-scraper.json) |
| [Unstop Scraper](https://apify.com/data_daemon/unstop-scraper) | Unstop jobs, internships, hackathons and competitions with salary or stipend, prizes, deadlines and eligibility | `g822pXuHqVz1LRaxK` | [python](python/unstop-scraper.py) · [node](node/unstop-scraper.mjs) · [n8n](n8n/unstop-scraper.json) |
| [Gupy Jobs Scraper](https://apify.com/data_daemon/gupy-jobs-scraper) | Brazil jobs from the Gupy portal with full descriptions, city, state, workplace type and contract type | `nUNyemqHBGy9ZfzAt` | [python](python/gupy-jobs-scraper.py) · [node](node/gupy-jobs-scraper.mjs) · [n8n](n8n/gupy-jobs-scraper.json) |
| [India New Company Registrations](https://apify.com/data_daemon/india-new-company-registrations) | newly incorporated Indian companies from the MCA register: CIN, type, RoC, state, NIC activity, capital, registered office | `Z4okzsYXSCsoUfUXg` | [python](python/india-new-company-registrations.py) · [node](node/india-new-company-registrations.mjs) · [n8n](n8n/india-new-company-registrations.json) |
| [WorkIndia Jobs Scraper](https://apify.com/data_daemon/workindia-jobs-scraper) | WorkIndia (workindia.in) India jobs with monthly salary range, city, locality, PIN, category and full description | `xwVW54YeKxvNMEmaW` | [python](python/workindia-jobs-scraper.py) · [node](node/workindia-jobs-scraper.mjs) · [n8n](n8n/workindia-jobs-scraper.json) |
| [Cutshort Jobs Scraper](https://apify.com/data_daemon/cutshort-jobs-scraper) | Cutshort (cutshort.io) India startup and tech jobs with salary range, experience, skills, remote policy, company profile and full description | `3UpZjg2ohiuXiVqsk` | [python](python/cutshort-jobs-scraper.py) · [node](node/cutshort-jobs-scraper.mjs) · [n8n](n8n/cutshort-jobs-scraper.json) |
| [Zap Imoveis & VivaReal Scraper](https://apify.com/data_daemon/zap-imoveis-vivareal-scraper) | Brazil property listings from Zap Imoveis and VivaReal: price, condo fee, IPTU, area, rooms, coordinates, agency | `RBeudBKQMko3wcD0p` | [python](python/zap-imoveis-vivareal-scraper.py) · [node](node/zap-imoveis-vivareal-scraper.mjs) · [n8n](n8n/zap-imoveis-vivareal-scraper.json) |
| [Magicbricks Scraper](https://apify.com/data_daemon/magicbricks-property-scraper) | Magicbricks India property listings: price, price per sq ft, carpet area, BHK, furnishing, locality, project, coordinates | `hR1IF1Ih1Z2XgF1Zh` | [python](python/magicbricks-property-scraper.py) · [node](node/magicbricks-property-scraper.mjs) · [n8n](n8n/magicbricks-property-scraper.json) |
| [ImportYeti Scraper](https://apify.com/data_daemon/importyeti-scraper) | US import records from ImportYeti: latest bills of lading per importer or supplier, or a company profile with top suppliers | `BtLGgUkBwf8NFc4Cl` | [python](python/importyeti-scraper.py) · [node](node/importyeti-scraper.mjs) · [n8n](n8n/importyeti-scraper.json) |
| [OnlineJobs.ph Scraper](https://apify.com/data_daemon/onlinejobs-ph-scraper) | OnlineJobs.ph Philippine remote and virtual-assistant jobs with wage parsed to min/max/currency/period, hours per week, skills and full description | `aB8dgZ90P3f9LQtO4` | [python](python/onlinejobs-ph-scraper.py) · [node](node/onlinejobs-ph-scraper.mjs) · [n8n](n8n/onlinejobs-ph-scraper.json) |
| [Naukri Jobs Scraper](https://apify.com/data_daemon/naukri-jobs-scraper) | Naukri.com jobs with salary in LPA, experience, skills, applicants, views, AmbitionBox rating and full description; whole-board daily export and only-new mode | `DOYOSKHQvhLynNBd7` | [python](python/naukri-jobs-scraper.py) · [node](node/naukri-jobs-scraper.mjs) · [n8n](n8n/naukri-jobs-scraper.json) |
| [India Jobs Feed](https://apify.com/data_daemon/india-jobs-feed) | one search across ten Indian job boards (Naukri, IIMJobs, Hirist, foundit, Instahyre, Shine, Cutshort, Apna, WorkIndia, Unstop) in one schema with salary in LPA and cross-board duplicates folded | `4i5PwMsrMLQ4GCFxH` | [python](python/india-jobs-feed.py) · [node](node/india-jobs-feed.mjs) · [n8n](n8n/india-jobs-feed.json) |
| [Career Site Jobs API](https://apify.com/data_daemon/career-site-jobs-scraper) | jobs from company career sites on Workday, Greenhouse, Lever, Ashby and SmartRecruiters in one schema: title, location, remote, salary range, date, full description, apply URL; cross-company search and only-new mode | `3HfhejYK8brznYLcG` | [python](python/career-site-jobs-scraper.py) · [node](node/career-site-jobs-scraper.mjs) · [n8n](n8n/career-site-jobs-scraper.json) |
| [Company Domain Finder](https://apify.com/data_daemon/company-domain-finder) | company names to official domains and websites with a confidence score, the LinkedIn company page, social links, logo and alternatives; domains to LinkedIn and social links | `roygup1whhOGJLYtw` | [python](python/company-domain-finder.py) · [node](node/company-domain-finder.mjs) · [n8n](n8n/company-domain-finder.json) |
| [Python Code Runner](https://apify.com/data_daemon/python-code-runner) | your own Python (pandas) or DuckDB SQL on rows from an Apify Dataset or a JSON array, results back as dataset rows; errors come back as data | `EokV1Lm140iPjW5Er` | [python](python/python-code-runner.py) · [node](node/python-code-runner.mjs) · [n8n](n8n/python-code-runner.json) |
| [Podcast Transcript API](https://apify.com/data_daemon/podcast-transcript-api) | podcast transcripts from a show name, an Apple Podcasts or Spotify link, an RSS feed or an audio/video file link: full text, timestamps, SRT and episode details | `UsQxoKWkJ1eolxgIU` | [python](python/podcast-transcript-api.py) · [node](node/podcast-transcript-api.mjs) · [n8n](n8n/podcast-transcript-api.json) |
| [Instagram Reels Transcript](https://apify.com/data_daemon/reels-transcript-api) | transcripts of public Instagram Reels, TikTok and Facebook videos from links or an Apify scraper dataset: text, timestamped segments, SRT and the opening hook | `Zpprp0eeERPVFu2gB` | [python](python/reels-transcript-api.py) · [node](node/reels-transcript-api.mjs) · [n8n](n8n/reels-transcript-api.json) |
| [SpyFu Scraper](https://apify.com/data_daemon/spyfu-seo-ppc-scraper) | SpyFu's SEO and Google Ads estimates for a list of domains, one row per domain: organic keywords, clicks and value, paid keywords, estimated monthly ad budget, competitors, and monthly history in the full report | `gX884VVsAaAkEctN7` | [python](python/spyfu-seo-ppc-scraper.py) · [node](node/spyfu-seo-ppc-scraper.mjs) · [n8n](n8n/spyfu-seo-ppc-scraper.json) |
<!-- actors:end -->

Guides and a page per API with live prices: https://datadmon.github.io/ (machine-readable index: https://datadmon.github.io/llms.txt).

The hex id and `data_daemon/<name>` are interchangeable everywhere in the Apify API (write the name as `data_daemon~<name>` inside URLs).

## Ready-to-fork templates (GitHub Actions)

Complete tools you copy with **Use this template**, add an `APIFY_TOKEN` secret, and leave running:

| Template | What it does |
|---|---|
| [india-job-alerts](https://github.com/datadmon/india-job-alerts) | New jobs from IIMJobs, Hirist, Foundit and Instahyre every morning, to a GitHub issue, Slack, Telegram, Discord or CSV. |
| [uk-insolvency-monitor](https://github.com/datadmon/uk-insolvency-monitor) | Alert when a watchlist company appears in The Gazette (winding-up petitions, orders, administrations), matched by Companies House number. |
| [india-ipo-gmp-tracker](https://github.com/datadmon/india-ipo-gmp-tracker) | Daily IPO GMP table with estimated listing prices and a GMP history CSV, plus Telegram alerts. |

## Quick start (SDK)

```bash
pip install apify-client        # or: npm i apify-client
export APIFY_TOKEN=...          # https://console.apify.com/settings/integrations
python python/india-ipo-tracker.py
node node/iimjobs-jobs-scraper.mjs
```

## REST: one call in, data out

`run-sync-get-dataset-items` starts the actor, waits (up to 300 s) and returns the dataset items in the response. No SDK needed.

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/data_daemon~iimjobs-jobs-scraper/run-sync-get-dataset-items?clean=1" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"queries":["product manager"],"locations":["Bangalore","Mumbai"],"postedWithinDays":7,"maxJobsPerQuery":50}'
```

- Add `&format=csv&fields=title,company.name,locations,applicants,postedAt,url` for a CSV with chosen columns (also `xlsx`, `xml`, `rss`).
- For runs that can exceed 300 s (full-board exports, thousands of Oracle requisitions) start the run with `POST /v2/acts/{id}/runs`, poll `GET /v2/actor-runs/{runId}`, then read `GET /v2/datasets/{datasetId}/items`.
- Working versions of both patterns, for every actor: [`examples/run-sync/curl.sh`](examples/run-sync/curl.sh), [`run_sync.py`](examples/run-sync/run_sync.py) (stdlib only), [`run_sync.mjs`](examples/run-sync/run_sync.mjs) (Node 18+, no dependencies).

## Compare registered property sales across the UAE

[Combine Dubai and Abu Dhabi sales in one CSV](examples/uae-property-sales/) with Python 3.10+. Try it offline with the sample files. The example removes mortgages and gifts, keeps each sale, and labels how the two sources report dates and floor area.

## Schedule it: only new jobs, every morning

[`examples/only-new-jobs/`](examples/only-new-jobs/) is a daily loop for IIMJobs, Hirist, Foundit and Instahyre that returns each job once. It reads the actor's live input schema and uses `onlyNewSinceLastRun` (actor-side memory in your own Apify account, skipped jobs are not charged) or `skipJobIds` when the build offers them, and always keeps a local seen-ids file as a safety net. Python and Node versions, cron and GitHub Actions snippets included.

No-code alternative: in Apify Console, fill the input, *Save as task*, *Schedules → Create schedule* (daily), then in the task's *Integrations* tab add Google Sheets, Slack, a webhook, Make or Zapier.

## n8n

- [`n8n/iimjobs-new-jobs-to-google-sheets-and-slack.json`](n8n/iimjobs-new-jobs-to-google-sheets-and-slack.json): Schedule (08:00 daily) → HTTP Request to `run-sync-get-dataset-items` → Google Sheets *append or update* (matched on job `id`, so re-runs never duplicate rows) → one Slack message with the count. Uses only built-in n8n nodes.
- `n8n/<actor>.json`: the same schedule → HTTP Request → Google Sheets *append* pattern for every actor.

Import with *Workflows → Import from file*, then create two credentials: **Header Auth** (name `Authorization`, value `Bearer <your Apify token>`) for the HTTP Request node, and your Google Sheets (and Slack) account. Replace the sheet URL in the Google Sheets node.

## AI agents and MCP

- [`AGENTS.md`](AGENTS.md): every actor's id, when to use it (and when not to), a verified input example, output fields and list price, plus the REST/MCP/CLI call patterns and cost-sizing rules. Drop it into your agent's context or repository.
- [`skills/daemon-data-apify-actors/SKILL.md`](skills/daemon-data-apify-actors/SKILL.md): the same catalog as a skill with frontmatter, for Claude Code, Codex and other skill-aware assistants.
- MCP: add `https://mcp.apify.com?tools=data_daemon/iimjobs-jobs-scraper,data_daemon/india-ipo-tracker` (any list of our actor names) to your MCP client, with header `Authorization: Bearer <APIFY_TOKEN>` or OAuth. Docs: https://docs.apify.com/platform/integrations/mcp

## Pricing (list prices, December 2026)

Pay per event; platform compute is included. The actor page shows the price for your Apify plan.

| Actor | Events |
|---|---|
| IIMJobs, Hirist | `job` $0.005 with the description included → $5 per 1,000 jobs, plus `apify-actor-start` $0.001 per run |
| Oracle HCM | `job` $0.005 with details included, plus `apify-actor-start` $0.001 per run |
| India IPO Tracker | `report-row` $0.005; `ipo-detail` $0.015 when `includeIpoDetails` is on |
| Tickertape | `quote-row` $0.002 (index constituent or screener row); `stock-profile` $0.02 (full profile) |
| Dubai DLD | `transaction` $0.002 |
| UK Gazette | `notice` $0.002 + `notice-details` $0.003 when `includeLinkedData` is on (default) |
| Foundit | `job` $0.0008 with the description included → $0.80 per 1,000 jobs, plus `apify-actor-start` $0.001 per run |
| Instahyre | `job` $0.0008 with the description included → $0.80 per 1,000 jobs, plus `apify-actor-start` $0.001 per run |
| Welcome to the Jungle | `job` $0.0008 with description included + $0.001 per run (Free/Starter); France-focused public board, separate US/UK matching inventory excluded |
| Luma | `event` $0.0015 with details included → $1.50 per 1,000 events, plus `apify-actor-start` $0.001 per run |

Apify's free plan includes $5 of usage a month, enough to try every example here. Cap test runs with `maxJobs` / `maxItems`.

## Support

Bug or missing field? Open an issue on the actor's *Issues* tab on Apify (fastest) or here. A quick review on the actor page helps other users find it.

MIT licensed. Not affiliated with IIMJobs, Hirist, foundit, Instahyre, Oracle, Tickertape, Chittorgarh, InvestorGain, the Dubai Land Department, The Gazette or Luma.
