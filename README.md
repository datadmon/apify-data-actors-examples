# Daemon Data - Apify actor examples

Use these **Python, Node.js, curl and n8n** examples to try the [Daemon Data Actors on Apify](https://apify.com/data_daemon). The [agent guide](AGENTS.md) and [skill](skills/daemon-data-apify-actors/SKILL.md) cover the Actors listed here.

**Check the cost before running.** Choose a small result limit and set a spending cap in Apify. Billing units vary by Actor. Some charge for starting a run even if it returns no rows. A source can limit the visible history or require a managed proxy. See the linked Store page for current prices and coverage.

## TikTok, Instagram and Threads in a spreadsheet

Start with the [offline social report](examples/social-metrics/README.md). Compare two exports using the included samples or your own JSON files. It runs locally without an Apify account. If you need live data, the [profile list cleaner](https://datadmon.github.io/tools/social-profile-list/) turns pasted public account links into one input per platform.

| What to measure | Python, Node or Sheets | What the sample can return | List price for the full sample |
|---|---|---|---|
| [TikTok plays and saves](https://apify.com/data_daemon/tiktok-profile-scraper) | [Python](python/tiktok-profile-scraper.py) · [Node](node/tiktok-profile-scraper.mjs) · [n8n](n8n/tiktok-profile-scraper.json) | 5 recent videos from one account | $0.001 |
| [Instagram collaborations](https://apify.com/data_daemon/instagram-profile-scraper) | [Python](python/instagram-profile-scraper.py) · [Node](node/instagram-profile-scraper.mjs) · [n8n](n8n/instagram-profile-scraper.json) | 2 profile rows with visible posts | $0.00058 |
| [Threads post changes](https://apify.com/data_daemon/threads-scraper) | [Python](python/threads-scraper.py) · [Node](node/threads-scraper.mjs) · [n8n](n8n/threads-scraper.json) | 8 distinct posts in total | $0.00232 |

Running a Python or Node file with no arguments previews its input. The three Sheets templates start manually. Each execution can spend up to $0.01 on Apify and appends data to the sheet. Repeating an order can charge again. See the [setup and column names](examples/social-metrics/README.md#google-sheets) before you connect a sheet.

## India Jobs MCP client setup

[India Jobs MCP](https://apify.com/data_daemon/india-jobs-mcp) gives agents five tools across ten Indian boards.
Use the [tested Claude Desktop/Code, Cursor and Gemini CLI configs](mcp/india-jobs-mcp/README.md), including
Bearer-header setup and a discovery-only connection check. Board searches charge your own Apify account.

## Actors

<!-- actors:start -->
| Actor | Data | Actor ID | Examples |
|---|---|---|---|
| [Get on Board Jobs Scraper](https://apify.com/data_daemon/getonbrd-jobs-scraper) | LATAM tech jobs with monthly USD salary, full descriptions, country eligibility and persistent only-new feeds | `S9jm2Eykh93efOMpg` | [docs](https://datadmon.github.io/actors/getonbrd-jobs-scraper/) · [python](python/getonbrd-jobs-scraper.py) · [node](node/getonbrd-jobs-scraper.mjs) · [n8n](n8n/getonbrd-jobs-scraper.json) · [mcp](mcp/getonbrd-jobs-scraper/server.json) |
| [Welcome to the Jungle Jobs Scraper](https://apify.com/data_daemon/welcome-to-the-jungle-jobs-scraper) | France-focused public WTTJ board jobs with descriptions, company profiles and only-new feeds | `rJLnujVhP6ucdnrof` | [docs](https://datadmon.github.io/actors/welcome-to-the-jungle-jobs-scraper/) · [python](python/welcome-to-the-jungle-jobs-scraper.py) · [node](node/welcome-to-the-jungle-jobs-scraper.mjs) · [n8n](n8n/welcome-to-the-jungle-jobs-scraper.json) · [mcp](mcp/welcome-to-the-jungle-jobs-scraper/server.json) |
| [IIMJobs Jobs Scraper](https://apify.com/data_daemon/iimjobs-jobs-scraper) | India MBA, finance, consulting and management jobs with full descriptions | `fEBnL9mUQr81TGuh4` | [docs](https://datadmon.github.io/actors/iimjobs-jobs-scraper/) · [python](python/iimjobs-jobs-scraper.py) · [node](node/iimjobs-jobs-scraper.mjs) · [n8n](n8n/iimjobs-jobs-scraper.json) · [mcp](mcp/iimjobs-jobs-scraper/server.json) |
| [Hirist.tech Jobs Scraper](https://apify.com/data_daemon/hirist-jobs-scraper) | India IT and tech jobs with full descriptions, skills, salary when disclosed | `z2fAtS4KgvaqkK85b` | [docs](https://datadmon.github.io/actors/hirist-jobs-scraper/) · [python](python/hirist-jobs-scraper.py) · [node](node/hirist-jobs-scraper.mjs) · [n8n](n8n/hirist-jobs-scraper.json) · [mcp](mcp/hirist-jobs-scraper/server.json) |
| [Oracle HCM / Recruiting Cloud Jobs Scraper](https://apify.com/data_daemon/oracle-hcm-jobs-scraper) | every requisition on any Oracle Recruiting Cloud career site | `ADeJJ5VJCcUqYI87X` | [docs](https://datadmon.github.io/actors/oracle-hcm-jobs-scraper/) · [python](python/oracle-hcm-jobs-scraper.py) · [node](node/oracle-hcm-jobs-scraper.mjs) · [n8n](n8n/oracle-hcm-jobs-scraper.json) · [mcp](mcp/oracle-hcm-jobs-scraper/server.json) |
| [India IPO Tracker](https://apify.com/data_daemon/india-ipo-tracker) | IPO dates and status, QIB, NII and retail subscription, and listing results | `Q8tYzzX5YLgPLbQu4` | [docs](https://datadmon.github.io/actors/india-ipo-tracker/) · [python](python/india-ipo-tracker.py) · [node](node/india-ipo-tracker.mjs) · [n8n](n8n/india-ipo-tracker.json) · [mcp](mcp/india-ipo-tracker/server.json) |
| [Tickertape India Stocks Scraper](https://apify.com/data_daemon/tickertape-stocks-scraper) | NSE/BSE index constituents, ratio screener, full stock profiles | `LjrpONBpsSkqWrHs5` | [docs](https://datadmon.github.io/actors/tickertape-stocks-scraper/) · [python](python/tickertape-stocks-scraper.py) · [node](node/tickertape-stocks-scraper.mjs) · [n8n](n8n/tickertape-stocks-scraper.json) · [mcp](mcp/tickertape-stocks-scraper/server.json) |
| [Dubai DLD Property Transactions](https://apify.com/data_daemon/dubai-property-transactions) | Dubai Land Department sales, mortgages and gifts with AED value and price/sqm | `fSoMCyHMdU0YHp4kk` | [docs](https://datadmon.github.io/actors/dubai-property-transactions/) · [python](python/dubai-property-transactions.py) · [node](node/dubai-property-transactions.mjs) · [n8n](n8n/dubai-property-transactions.json) · [mcp](mcp/dubai-property-transactions/server.json) |
| [Dubai Rent Contracts (Ejari)](https://apify.com/data_daemon/dubai-rent-contracts) | Dubai Ejari registered rent contracts from DLD open data: annual rent AED, rent/sqm, area, project, new vs renewed, lease dates | `sWQ0zNlAEiVGQhnkG` | [docs](https://datadmon.github.io/actors/dubai-rent-contracts/) · [python](python/dubai-rent-contracts.py) · [node](node/dubai-rent-contracts.mjs) · [n8n](n8n/dubai-rent-contracts.json) · [mcp](mcp/dubai-rent-contracts/server.json) |
| [Jobgether Scraper (remote jobs)](https://apify.com/data_daemon/jobgether-jobs-scraper) | Jobgether remote jobs: company, the countries or regions a job is open to, employment type, seniority, salary when shown, skills, posting time and the employer's apply link; full description on request; only-new feed | `oQDt3G0SuaslWyJec` | [docs](https://datadmon.github.io/actors/jobgether-jobs-scraper/) · [python](python/jobgether-jobs-scraper.py) · [node](node/jobgether-jobs-scraper.mjs) · [n8n](n8n/jobgether-jobs-scraper.json) · [mcp](mcp/jobgether-jobs-scraper/server.json) |
| [HKEX News: Announcements, Director Dealings & CCASS (Hong Kong)](https://apify.com/data_daemon/hkex-news-filings) | Hong Kong Exchange data: HKEXnews announcements with category, title and document link; director and substantial-shareholder dealings (disclosure of interests) with shares, average price and holding afterwards; CCASS shareholding by participant | `qtn4fSQcCZUvhUjW3` | [docs](https://datadmon.github.io/actors/hkex-news-filings/) · [python](python/hkex-news-filings.py) · [node](node/hkex-news-filings.mjs) · [n8n](n8n/hkex-news-filings.json) · [mcp](mcp/hkex-news-filings/server.json) |
| [Abu Dhabi Property Transactions (ADREC sold prices)](https://apify.com/data_daemon/abu-dhabi-property-transactions) | Abu Dhabi property sales from ADREC market data since 2019: AED price, price per sqm, sold area, municipality, district, community, project, property type, bedrooms, off-plan or ready, primary or resale | `kekPVFHgEf84zp1O2` | [docs](https://datadmon.github.io/actors/abu-dhabi-property-transactions/) · [python](python/abu-dhabi-property-transactions.py) · [node](node/abu-dhabi-property-transactions.mjs) · [n8n](n8n/abu-dhabi-property-transactions.json) · [mcp](mcp/abu-dhabi-property-transactions/server.json) |
| [Dubai Real Estate Projects (DLD register)](https://apify.com/data_daemon/dubai-real-estate-projects) | projects with a date in the current year in the Dubai Land Department register: developer, status, declared value, escrow account, % completed, units, area, approval and completion dates; plus the registered-developers list | `hWi68uNKaalGylgiP` | [docs](https://datadmon.github.io/actors/dubai-real-estate-projects/) · [python](python/dubai-real-estate-projects.py) · [node](node/dubai-real-estate-projects.mjs) · [n8n](n8n/dubai-real-estate-projects.json) · [mcp](mcp/dubai-real-estate-projects/server.json) |
| [Saudi Etimad Tenders (government tenders & awards)](https://apify.com/data_daemon/saudi-etimad-tenders) | Saudi government tenders from the Etimad portal: agency, type, activity, region, Gregorian and Hijri deadlines, document fee, status; detail pages add purpose, contract duration and award results (bidders, winning supplier, amount) | `exAkYmXl5W8aoBart` | [docs](https://datadmon.github.io/actors/saudi-etimad-tenders/) · [python](python/saudi-etimad-tenders.py) · [node](node/saudi-etimad-tenders.mjs) · [n8n](n8n/saudi-etimad-tenders.json) · [mcp](mcp/saudi-etimad-tenders/server.json) |
| [NSE Corporate Announcements & Filings (India)](https://apify.com/data_daemon/nse-corporate-announcements) | NSE India corporate filings: announcements with category, summary and PDF link, corporate actions with ex-dates, board meetings, bulk and block deals, credit ratings, shareholding patterns and IPO offer documents | `eSClXUsJuOu5RdzmW` | [docs](https://datadmon.github.io/actors/nse-corporate-announcements/) · [python](python/nse-corporate-announcements.py) · [node](node/nse-corporate-announcements.mjs) · [n8n](n8n/nse-corporate-announcements.json) · [mcp](mcp/nse-corporate-announcements/server.json) |
| [BSE Corporate Announcements & Filings (India)](https://apify.com/data_daemon/bse-corporate-announcements) | BSE India corporate filings: announcements with category, summary and PDF link, corporate actions with ex-dates, board meetings, the results calendar and bulk and block deals | `86mVYH25XQi6IcJn7` | [docs](https://datadmon.github.io/actors/bse-corporate-announcements/) · [python](python/bse-corporate-announcements.py) · [node](node/bse-corporate-announcements.mjs) · [n8n](n8n/bse-corporate-announcements.json) · [mcp](mcp/bse-corporate-announcements/server.json) |
| [ChatGPT Product Feed Generator (Business Hub CSV / JSONL)](https://apify.com/data_daemon/chatgpt-product-feed-generator) | OpenAI product feed for ChatGPT Business Hub built from a Google Merchant feed, a WooCommerce store or schema.org product pages, with every row checked against the spec | `6cuh8ouL5WfAtpXi1` | [docs](https://datadmon.github.io/actors/chatgpt-product-feed-generator/) · [python](python/chatgpt-product-feed-generator.py) · [node](node/chatgpt-product-feed-generator.mjs) · [n8n](n8n/chatgpt-product-feed-generator.json) · [mcp](mcp/chatgpt-product-feed-generator/server.json) |
| [India Company Data API (MCA): CIN Lookup, Directors & Email](https://apify.com/data_daemon/india-company-data) | Indian companies by CIN or name from the MCA register: status, capital, registered office, company email, directors with DIN; watchlist mode for changes | `z0EYyFoqRpeqe0qMa` | [docs](https://datadmon.github.io/actors/india-company-data/) · [python](python/india-company-data.py) · [node](node/india-company-data.mjs) · [n8n](n8n/india-company-data.json) · [mcp](mcp/india-company-data/server.json) |
| [UK Gazette Insolvency Notices](https://apify.com/data_daemon/uk-gazette-insolvency-notices) | winding-up petitions, administrations, liquidations from The Gazette | `4We8IBpLtJp6OkQd8` | [docs](https://datadmon.github.io/actors/uk-gazette-insolvency-notices/) · [python](python/uk-gazette-insolvency-notices.py) · [node](node/uk-gazette-insolvency-notices.mjs) · [n8n](n8n/uk-gazette-insolvency-notices.json) · [mcp](mcp/uk-gazette-insolvency-notices/server.json) |
| [Foundit (Monster India) Jobs Scraper](https://apify.com/data_daemon/foundit-jobs-scraper) | foundit.in jobs by keyword, city, experience and freshness, full descriptions included | `UdAJvB5H72gNbfQfM` | [docs](https://datadmon.github.io/actors/foundit-jobs-scraper/) · [python](python/foundit-jobs-scraper.py) · [node](node/foundit-jobs-scraper.mjs) · [n8n](n8n/foundit-jobs-scraper.json) · [mcp](mcp/foundit-jobs-scraper/server.json) |
| [Instahyre Jobs Scraper](https://apify.com/data_daemon/instahyre-jobs-scraper) | India tech jobs from product companies and startups by skill, city, experience and company size, full descriptions included | `GMe0nzJEhMj9PV8Mb` | [docs](https://datadmon.github.io/actors/instahyre-jobs-scraper/) · [python](python/instahyre-jobs-scraper.py) · [node](node/instahyre-jobs-scraper.mjs) · [n8n](n8n/instahyre-jobs-scraper.json) · [mcp](mcp/instahyre-jobs-scraper/server.json) |
| [Luma Events Scraper](https://apify.com/data_daemon/luma-events-scraper) | lu.ma events by city, category, keyword or calendar: dates, venue, tickets, hosts | `51GnTTp3L9zzrKcb7` | [docs](https://datadmon.github.io/actors/luma-events-scraper/) · [python](python/luma-events-scraper.py) · [node](node/luma-events-scraper.mjs) · [n8n](n8n/luma-events-scraper.json) · [mcp](mcp/luma-events-scraper/server.json) |
| [Apna Jobs Scraper](https://apify.com/data_daemon/apna-jobs-scraper) | Apna (apna.co) India jobs with salary, locality, department, work mode and full descriptions; full-board export | `B2p841zTWw3MlLWxy` | [docs](https://datadmon.github.io/actors/apna-jobs-scraper/) · [python](python/apna-jobs-scraper.py) · [node](node/apna-jobs-scraper.mjs) · [n8n](n8n/apna-jobs-scraper.json) · [mcp](mcp/apna-jobs-scraper/server.json) |
| [Shine Jobs Scraper](https://apify.com/data_daemon/shine-jobs-scraper) | Shine.com India jobs by keyword and city with full descriptions, salary range, experience, skills and industry | `q1hOetk2h2sebleR2` | [docs](https://datadmon.github.io/actors/shine-jobs-scraper/) · [python](python/shine-jobs-scraper.py) · [node](node/shine-jobs-scraper.mjs) · [n8n](n8n/shine-jobs-scraper.json) · [mcp](mcp/shine-jobs-scraper/server.json) |
| [Unstop Scraper](https://apify.com/data_daemon/unstop-scraper) | Unstop jobs, internships, hackathons and competitions with salary or stipend, prizes, deadlines and eligibility | `g822pXuHqVz1LRaxK` | [docs](https://datadmon.github.io/actors/unstop-scraper/) · [python](python/unstop-scraper.py) · [node](node/unstop-scraper.mjs) · [n8n](n8n/unstop-scraper.json) · [mcp](mcp/unstop-scraper/server.json) |
| [Gupy Jobs Scraper](https://apify.com/data_daemon/gupy-jobs-scraper) | Brazil jobs from the Gupy portal with full descriptions, city, state, workplace type and contract type | `nUNyemqHBGy9ZfzAt` | [docs](https://datadmon.github.io/actors/gupy-jobs-scraper/) · [python](python/gupy-jobs-scraper.py) · [node](node/gupy-jobs-scraper.mjs) · [n8n](n8n/gupy-jobs-scraper.json) · [mcp](mcp/gupy-jobs-scraper/server.json) |
| [India New Company Registrations](https://apify.com/data_daemon/india-new-company-registrations) | newly incorporated Indian companies from the MCA register: CIN, type, RoC, state, NIC activity, capital, registered office | `Z4okzsYXSCsoUfUXg` | [docs](https://datadmon.github.io/actors/india-new-company-registrations/) · [python](python/india-new-company-registrations.py) · [node](node/india-new-company-registrations.mjs) · [n8n](n8n/india-new-company-registrations.json) · [mcp](mcp/india-new-company-registrations/server.json) |
| [WorkIndia Jobs Scraper](https://apify.com/data_daemon/workindia-jobs-scraper) | WorkIndia (workindia.in) India jobs with monthly salary range, city, locality, PIN, category and full description | `xwVW54YeKxvNMEmaW` | [docs](https://datadmon.github.io/actors/workindia-jobs-scraper/) · [python](python/workindia-jobs-scraper.py) · [node](node/workindia-jobs-scraper.mjs) · [n8n](n8n/workindia-jobs-scraper.json) · [mcp](mcp/workindia-jobs-scraper/server.json) |
| [Cutshort Jobs Scraper](https://apify.com/data_daemon/cutshort-jobs-scraper) | Cutshort (cutshort.io) India startup and tech jobs with salary range, experience, skills, remote policy, company profile and full description | `3UpZjg2ohiuXiVqsk` | [docs](https://datadmon.github.io/actors/cutshort-jobs-scraper/) · [python](python/cutshort-jobs-scraper.py) · [node](node/cutshort-jobs-scraper.mjs) · [n8n](n8n/cutshort-jobs-scraper.json) · [mcp](mcp/cutshort-jobs-scraper/server.json) |
| [Zap Imoveis & VivaReal Scraper](https://apify.com/data_daemon/zap-imoveis-vivareal-scraper) | Brazil property listings from Zap Imoveis and VivaReal: price, condo fee, IPTU, area, rooms, coordinates, agency | `RBeudBKQMko3wcD0p` | [docs](https://datadmon.github.io/actors/zap-imoveis-vivareal-scraper/) · [python](python/zap-imoveis-vivareal-scraper.py) · [node](node/zap-imoveis-vivareal-scraper.mjs) · [n8n](n8n/zap-imoveis-vivareal-scraper.json) · [mcp](mcp/zap-imoveis-vivareal-scraper/server.json) |
| [Magicbricks Scraper](https://apify.com/data_daemon/magicbricks-property-scraper) | Magicbricks India property listings: price, price per sq ft, carpet area, BHK, furnishing, locality, project, coordinates | `hR1IF1Ih1Z2XgF1Zh` | [docs](https://datadmon.github.io/actors/magicbricks-property-scraper/) · [python](python/magicbricks-property-scraper.py) · [node](node/magicbricks-property-scraper.mjs) · [n8n](n8n/magicbricks-property-scraper.json) · [mcp](mcp/magicbricks-property-scraper/server.json) |
| [ImportYeti Scraper](https://apify.com/data_daemon/importyeti-scraper) | US import records from ImportYeti: latest bills of lading per importer or supplier, or a company profile with top suppliers | `BtLGgUkBwf8NFc4Cl` | [docs](https://datadmon.github.io/actors/importyeti-scraper/) · [python](python/importyeti-scraper.py) · [node](node/importyeti-scraper.mjs) · [n8n](n8n/importyeti-scraper.json) · [mcp](mcp/importyeti-scraper/server.json) |
| [OnlineJobs.ph Scraper](https://apify.com/data_daemon/onlinejobs-ph-scraper) | OnlineJobs.ph Philippine remote and virtual-assistant jobs with wage parsed to min/max/currency/period, hours per week, skills and full description | `aB8dgZ90P3f9LQtO4` | [docs](https://datadmon.github.io/actors/onlinejobs-ph-scraper/) · [python](python/onlinejobs-ph-scraper.py) · [node](node/onlinejobs-ph-scraper.mjs) · [n8n](n8n/onlinejobs-ph-scraper.json) · [mcp](mcp/onlinejobs-ph-scraper/server.json) |
| [Naukri Jobs Scraper](https://apify.com/data_daemon/naukri-jobs-scraper) | Naukri.com jobs with salary in LPA, experience, skills, applicants, views, AmbitionBox rating and full description; whole-board daily export and only-new mode | `DOYOSKHQvhLynNBd7` | [docs](https://datadmon.github.io/actors/naukri-jobs-scraper/) · [python](python/naukri-jobs-scraper.py) · [node](node/naukri-jobs-scraper.mjs) · [n8n](n8n/naukri-jobs-scraper.json) · [mcp](mcp/naukri-jobs-scraper/server.json) |
| [India Jobs Feed](https://apify.com/data_daemon/india-jobs-feed) | one search across ten Indian job boards (Naukri, IIMJobs, Hirist, foundit, Instahyre, Shine, Cutshort, Apna, WorkIndia, Unstop) in one schema with salary in LPA and cross-board duplicates folded | `4i5PwMsrMLQ4GCFxH` | [docs](https://datadmon.github.io/actors/india-jobs-feed/) · [python](python/india-jobs-feed.py) · [node](node/india-jobs-feed.mjs) · [n8n](n8n/india-jobs-feed.json) · [mcp](mcp/india-jobs-feed/server.json) |
| [Career Site Jobs API](https://apify.com/data_daemon/career-site-jobs-scraper) | jobs from company career sites on Workday, Greenhouse, Lever, Ashby and SmartRecruiters in one schema: title, location, remote, salary range, date, full description, apply URL; cross-company search and only-new mode | `3HfhejYK8brznYLcG` | [docs](https://datadmon.github.io/actors/career-site-jobs-scraper/) · [python](python/career-site-jobs-scraper.py) · [node](node/career-site-jobs-scraper.mjs) · [n8n](n8n/career-site-jobs-scraper.json) · [mcp](mcp/career-site-jobs-scraper/server.json) |
| [Company Domain Finder](https://apify.com/data_daemon/company-domain-finder) | company names to official domains and websites with a confidence score, the LinkedIn company page, social links, logo and alternatives; domains to LinkedIn and social links | `roygup1whhOGJLYtw` | [docs](https://datadmon.github.io/actors/company-domain-finder/) · [python](python/company-domain-finder.py) · [node](node/company-domain-finder.mjs) · [n8n](n8n/company-domain-finder.json) · [mcp](mcp/company-domain-finder/server.json) |
| [Python Code Runner](https://apify.com/data_daemon/python-code-runner) | your own Python (pandas) or DuckDB SQL on rows from an Apify Dataset or a JSON array, results back as dataset rows; errors come back as data | `EokV1Lm140iPjW5Er` | [docs](https://datadmon.github.io/actors/python-code-runner/) · [python](python/python-code-runner.py) · [node](node/python-code-runner.mjs) · [n8n](n8n/python-code-runner.json) · [mcp](mcp/python-code-runner/server.json) |
| [Podcast Transcript API](https://apify.com/data_daemon/podcast-transcript-api) | podcast transcripts from a show name, an Apple Podcasts or Spotify link, an RSS feed or an audio/video file link: full text, timestamps, SRT and episode details | `UsQxoKWkJ1eolxgIU` | [docs](https://datadmon.github.io/actors/podcast-transcript-api/) · [python](python/podcast-transcript-api.py) · [node](node/podcast-transcript-api.mjs) · [n8n](n8n/podcast-transcript-api.json) · [mcp](mcp/podcast-transcript-api/server.json) |
| [TikTok Profile Scraper](https://apify.com/data_daemon/tiktok-profile-scraper) | Public videos with plays, likes, shares, saves, publish dates and follower counts. Choose the newest or most viewed. | `8dwkdjAHdWoBHPCTm` | [docs](https://datadmon.github.io/actors/tiktok-profile-scraper/) · [python](python/tiktok-profile-scraper.py) · [node](node/tiktok-profile-scraper.mjs) · [n8n](n8n/tiktok-profile-scraper.json) · [mcp](mcp/tiktok-profile-scraper/server.json) |
| [Instagram Profile Scraper](https://apify.com/data_daemon/instagram-profile-scraper) | Public profile totals and samples of up to six visible posts per profile, with shared posts counted once in the combined report. | `cKf55R5Yak0I0Knm9` | [docs](https://datadmon.github.io/actors/instagram-profile-scraper/) · [python](python/instagram-profile-scraper.py) · [node](node/instagram-profile-scraper.mjs) · [n8n](n8n/instagram-profile-scraper.json) · [mcp](mcp/instagram-profile-scraper/server.json) |
| [Threads Scraper](https://apify.com/data_daemon/threads-scraper) | Public Threads posts from a search, profile or post link. Compare first and later observations for changes in replies, reposts, quotes and likes. | `Tora6iB6130dsOau3` | [docs](https://datadmon.github.io/actors/threads-scraper/) · [python](python/threads-scraper.py) · [node](node/threads-scraper.mjs) · [n8n](n8n/threads-scraper.json) · [mcp](mcp/threads-scraper/server.json) |
| [Instagram Reels Transcript](https://apify.com/data_daemon/reels-transcript-api) | transcripts of public Instagram Reels, TikTok and Facebook videos from links or an Apify scraper dataset: text, timestamped segments, SRT and the opening hook | `Zpprp0eeERPVFu2gB` | [docs](https://datadmon.github.io/actors/reels-transcript-api/) · [python](python/reels-transcript-api.py) · [node](node/reels-transcript-api.mjs) · [n8n](n8n/reels-transcript-api.json) · [mcp](mcp/reels-transcript-api/server.json) |
| [SpyFu Scraper](https://apify.com/data_daemon/spyfu-seo-ppc-scraper) | SpyFu's SEO and Google Ads estimates for a list of domains, one row per domain: organic keywords, clicks and value, paid keywords, estimated monthly ad budget, competitors, and monthly history in the full report | `gX884VVsAaAkEctN7` | [docs](https://datadmon.github.io/actors/spyfu-seo-ppc-scraper/) · [python](python/spyfu-seo-ppc-scraper.py) · [node](node/spyfu-seo-ppc-scraper.mjs) · [n8n](n8n/spyfu-seo-ppc-scraper.json) · [mcp](mcp/spyfu-seo-ppc-scraper/server.json) |
| [Idealista Scraper](https://apify.com/data_daemon/idealista-scraper) | Idealista property listings in Spain, Italy and Portugal: price, price cuts, area, rooms, floor, coordinates, agency or private owner; homes, rooms, offices, garages and land, for sale or for rent | `kVyXvHbeTBOpRYN48` | [docs](https://datadmon.github.io/actors/idealista-scraper/) · [python](python/idealista-scraper.py) · [node](node/idealista-scraper.mjs) · [n8n](n8n/idealista-scraper.json) · [mcp](mcp/idealista-scraper/server.json) |
| [Fotocasa Scraper](https://apify.com/data_daemon/fotocasa-property-scraper) | Fotocasa property listings in Spain: price, price cuts, area, bedrooms, address, coordinates, full description, agency or private owner, publication time | `GLrUNCWWg3xeWMaU7` | [docs](https://datadmon.github.io/actors/fotocasa-property-scraper/) · [python](python/fotocasa-property-scraper.py) · [node](node/fotocasa-property-scraper.mjs) · [n8n](n8n/fotocasa-property-scraper.json) · [mcp](mcp/fotocasa-property-scraper/server.json) |
| [ImmoScout24 Scraper](https://apify.com/data_daemon/immobilienscout24-property-scraper) | ImmoScout24 property listings in Germany: price or cold rent, area, rooms, address, coordinates, private or agency; warm rent, deposit, year built and energy data with details | `t9lVYi6yaQHMz9anb` | [docs](https://datadmon.github.io/actors/immobilienscout24-property-scraper/) · [python](python/immobilienscout24-property-scraper.py) · [node](node/immobilienscout24-property-scraper.mjs) · [n8n](n8n/immobilienscout24-property-scraper.json) · [mcp](mcp/immobilienscout24-property-scraper/server.json) |
| [Bien'ici Scraper](https://apify.com/data_daemon/bienici-scraper) | Bien'ici property listings in France: price or rent, fees, area, rooms, DPE energy class, description, coordinates, agency, dates | `G8yZc0IT1JS7Ogkz3` | [docs](https://datadmon.github.io/actors/bienici-scraper/) · [python](python/bienici-scraper.py) · [node](node/bienici-scraper.mjs) · [n8n](n8n/bienici-scraper.json) · [mcp](mcp/bienici-scraper/server.json) |
| [Otodom, Storia & Imovirtual Scraper](https://apify.com/data_daemon/otodom-storia-imovirtual-scraper) | property listings from Otodom (Poland), Storia (Romania) and Imovirtual (Portugal) in one schema: price, price per sqm, area, rooms, floor, address, agency, dates; coordinates and description with details | `3PKAkHaweKxqYj7bO` | [docs](https://datadmon.github.io/actors/otodom-storia-imovirtual-scraper/) · [python](python/otodom-storia-imovirtual-scraper.py) · [node](node/otodom-storia-imovirtual-scraper.mjs) · [n8n](n8n/otodom-storia-imovirtual-scraper.json) · [mcp](mcp/otodom-storia-imovirtual-scraper/server.json) |
| [RealForeclose & RealTaxDeed Auctions + Ohio Sheriff Sales](https://apify.com/data_daemon/realforeclose-realtaxdeed-auctions) | US county foreclosure, tax deed and sheriff sale auctions from 183 county sites in Florida, Ohio, Colorado, Arizona and New Jersey: sale day, case and parcel number, address, opening bid, judgment amount, status and sold amount | `bz1o67CgrEVmAS16O` | [docs](https://datadmon.github.io/actors/realforeclose-realtaxdeed-auctions/) · [python](python/realforeclose-realtaxdeed-auctions.py) · [node](node/realforeclose-realtaxdeed-auctions.mjs) · [n8n](n8n/realforeclose-realtaxdeed-auctions.json) · [mcp](mcp/realforeclose-realtaxdeed-auctions/server.json) |
| [ElevenLabs Text to Speech (own API key)](https://apify.com/data_daemon/elevenlabs-text-to-speech-api) | ElevenLabs text to speech with your own ElevenLabs API key: one MP3 per text, batch or dataset row; the example lists Voice Library voices, which needs no key | `e3VGGHkkguYjQnDlT` | [docs](https://datadmon.github.io/actors/elevenlabs-text-to-speech-api/) · [python](python/elevenlabs-text-to-speech-api.py) · [node](node/elevenlabs-text-to-speech-api.mjs) · [n8n](n8n/elevenlabs-text-to-speech-api.json) · [mcp](mcp/elevenlabs-text-to-speech-api/server.json) |
<!-- actors:end -->

Documentation: [datadmon.github.io](https://datadmon.github.io/) has a page per Actor, [how to call any of them](https://datadmon.github.io/docs/) and guides with measured data. [llms.txt](https://datadmon.github.io/llms.txt) is the machine-readable index.

The hex id and `data_daemon/<name>` are interchangeable everywhere in the Apify API (write the name as `data_daemon~<name>` inside URLs).

## Ready-to-fork templates (GitHub Actions)

Complete tools you copy with **Use this template**, add an `APIFY_TOKEN` secret, and leave running:

| Template | What it does |
|---|---|
| [india-job-alerts](https://github.com/datadmon/india-job-alerts) | New jobs from IIMJobs, Hirist, Foundit and Instahyre every morning, to a GitHub issue, Slack, Telegram, Discord or CSV. |
| [uk-insolvency-monitor](https://github.com/datadmon/uk-insolvency-monitor) | Alert when a watchlist company appears in The Gazette (winding-up petitions, orders, administrations), matched by Companies House number. |
| [india-ipo-gmp-tracker](https://github.com/datadmon/india-ipo-gmp-tracker) | Saves published rupee premiums when available. The 27 December check found none. An empty result preserves the CSV. |

## Preview, order and reopen a run

Run any file under `python/` or `node/` without arguments to inspect its exact input offline. No token or SDK is needed for the preview.

```bash
python python/india-ipo-tracker.py
node node/iimjobs-jobs-scraper.mjs
```

To order, set `APIFY_TOKEN` in your environment using a token from [Apify settings](https://console.apify.com/settings/integrations). Choose one SDK and one example. **Each `--buy` command starts a new paid run.** The number is a spending cap in USD for that run. Smaller caps can give partial results.

```bash
# Python 3.11+ · current IPOs, up to 20 rows
python -m pip install "apify-client>=3.6.1,<4"
python python/india-ipo-tracker.py --buy 0.10
```

```bash
# Node.js 22.15+ · IIMJobs, one keyword
npm install apify-client@3
node node/iimjobs-jobs-scraper.mjs --buy 0.26
```

**Keep the run ID.** If the command stops, replace `RUN_ID` below with that ID. If you received no ID, check [Runs](https://console.apify.com/actors/runs) before submitting again. A lost reply can still mean the order started.

```bash
python python/india-ipo-tracker.py --read RUN_ID
node node/iimjobs-jobs-scraper.mjs --read RUN_ID
```

The examples display the first record and count the dataset. To save every visible row from an existing order, use its run ID with the [resumable Python download](#save-a-large-dataset-or-recover-partial-rows). Check the run status message for spending and source limits.

**India Jobs Feed uses `--buy-per-board`** because it starts separately billed board searches. Its default ten boards at `--buy-per-board 0.12` allow up to $1.20 in board charges, plus platform usage for the feed. The limit applies to each board run. Reopen the parent run with `--read RUN_ID`.

### Read a quote before you order

For Dubai transactions, Dubai rents, Abu Dhabi sales, US county auctions, NSE filings and Saudi Etimad tenders, set the JSON field `"estimateOnly": true` on the Actor with the filters you want. Check the spelling and use a boolean. A missing or misspelled switch can start a paid export. This Dubai input quotes up to 50 sales from a seven-day week. Both dates count. Using `daysBack: 7` would include the end date and seven preceding dates.

```json
{"transactionGroup":"sales","fromDate":"2026-11-02","toDate":"2026-11-08","maxItems":50,"estimateOnly":true}
```

Keep the quote run ID. **An empty dataset is expected.** The result is a separate JSON record in that run’s default key-value store. To print it, set `APIFY_TOKEN` and run either command from the repository root. Both use GET requests only and work without an SDK.

```bash
python examples/run-sync/run_sync.py --read-quote RUN_ID
node examples/run-sync/run_sync.mjs --read-quote RUN_ID
```

In MCP, check the run with `get-actor-run`. Once it succeeds, call `get-key-value-store-record` with the two arguments below, then read `value`. For Abu Dhabi use `ESTIMATE.json` as the record key.

```json
{"runId":"RUN_ID","recordKey":"ESTIMATE"}
```

Check the quote date, coverage, warnings, row cap, price and timeout. A missing record or an incomplete count leaves the total unknown. An upper bound can exceed the number of rows delivered. The `readyInput` in a quote can start a **paid** export and may remove the row limit. Review the selection and set the spending limit separately before starting it. For an existing paid order use `--read RUN_ID`. See [how to cap an MCP order at $0.10](mcp/README.md#set-a-dollar-limit-for-one-order).

## REST: one call in, data out

`run-sync-get-dataset-items` starts the actor, waits (up to 300 s) and returns the dataset items in the response. No SDK needed.

The following paid request caps this IIMJobs run at $0.26. If the response times out, check Runs and use the existing run ID with the IIMJobs script above.

```bash
curl -q --silent --show-error --fail-with-body -X POST "https://api.apify.com/v2/acts/data_daemon~iimjobs-jobs-scraper/run-sync-get-dataset-items?clean=1&maxTotalChargeUsd=0.26" \
  -H "Authorization: Bearer ${APIFY_TOKEN:?Set APIFY_TOKEN}" -H "Content-Type: application/json" \
  -d '{"queries":["product manager"],"locations":["Bangalore","Mumbai"],"postedWithinDays":7,"maxJobsPerQuery":50,"maxJobs":50}'
```

- Add `&format=csv&fields=title,company.name,locations,applicants,postedAt,url` for a CSV with chosen columns (also `xlsx`, `xml`, `rss`).
- For runs that can exceed 300 s (full-board exports, thousands of Oracle requisitions) start the run with `POST /v2/acts/{id}/runs`, poll `GET /v2/actor-runs/{runId}`, then read `GET /v2/datasets/{datasetId}/items`.
The [Bash](examples/run-sync/curl.sh), [Python 3.10+](examples/run-sync/run_sync.py) and [Node 18+](examples/run-sync/run_sync.mjs) examples use the REST API without an SDK. Set `APIFY_TOKEN` in your environment. These commands run from `examples/run-sync`.

```bash
# Read an existing order as JSON. Substitute the run ID from Apify Console.
python run_sync.py --read RUN_ID > items.json
# Paid example. Start one IPO report with a $0.10 limit and print its run ID before waiting.
node run_sync.mjs data_daemon/india-ipo-tracker '{"reports":["currentIpos"],"maxItems":20}' --buy 0.10 --async > ipos.json
```

Every `--buy USD_LIMIT` starts a **new paid run**. After a timeout, check Runs in Console and use `--read RUN_ID` with any of the three scripts. Bash uses Python and the adjacent `run_sync.py` for reads and async orders. A limit can result in a partial delivery. Check the run's status message for details. For India Jobs Feed, use the [per-board example](python/india-jobs-feed.py) to limit child runs.

Use `--async` with Python or Node to get a run ID before a long order finishes. Both default readers keep all the rows in memory. For an Excel response, call `run_sync(..., fmt="xlsx")` or `runSync(..., { format: 'xlsx' })` and write the returned bytes or Buffer directly to a file.

### Save a large dataset or recover partial rows

Use the [Python reader](examples/run-sync/run_sync.py) with a run ID from [Apify Console](https://console.apify.com/actors/runs), even if you placed the order through another client. Set `APIFY_TOKEN` and run one of these commands from `examples/run-sync`. Both use GET requests only. Neither starts an Actor.

```bash
# A successful run, including a run that stopped at your spending limit
python run_sync.py --read RUN_ID --save my-export

# An aborted, timed-out or failed run with rows already saved
python run_sync.py --recover RUN_ID --save stopped-export
```

Use an empty local folder per run. If the download stops, **repeat the same command with the same folder**. The reader checks the saved bytes and continues from the last confirmed page. Leave `items.part` and `download.json` in place. If the source has changed, keep the old folder and choose a new one.

Open `my-export/items.jsonl` or `stopped-export/partial.jsonl` as UTF-8, one JSON object per line. The receipt in `download.json` records the run status, number of saved rows and file checksum. The reader counts empty positions for pagination and omits them from the file. A repeat after completion checks the local file without contacting Apify. Check the Actor’s status message in Console before treating the file as a whole market or date range.

## Compare registered property sales across the UAE

[Combine Dubai and Abu Dhabi sales in one CSV](examples/uae-property-sales/) with Python 3.10+. Try it offline with the sample files. The example removes mortgages and gifts, keeps each sale, and labels how the two sources report dates and floor area.

## Search NSE filings and quarterly results

[Load NSE exports into SQLite](examples/nse-filings/) and compare two filings for the same company and quarter. The offline Python example checks a saved cost estimate, streams JSON Lines, ignores repeat rows and keeps distinct versions. Includes four real sample rows. A separate [date range client](examples/nse-filings/#order-a-date-range-with-a-total-limit) checks a total spending limit and recovers interrupted downloads.

## Compare Saudi government bids and awards

[Find suppliers with multiple awards from the same agency](examples/etimad-awards/). This offline Python example combines Etimad JSON or JSON Lines exports into five CSVs. It keeps bids separate from winning amounts, excludes conflicting copies and shows which tenders have no named winner. Try four fictional tenders without an account or start with a free [five-tender quote](examples/etimad-awards/quote.json).

## Schedule it: only new jobs, every morning

[Python and Node examples for new jobs](examples/only-new-jobs/) cover IIMJobs, Hirist, Foundit and Instahyre. They check the live input schema and send supported history or exclusion fields before billing. Each also keeps a local list of job IDs. For a daily IIMJobs or Hirist search, use overlapping dates such as `--days 3` to catch jobs posted after yesterday’s run. `--max-usd` sets the run budget.

No-code alternative: in Apify Console, fill the input, *Save as task*, *Schedules → Create schedule* (daily), then in the task's *Integrations* tab add Google Sheets, Slack, a webhook, Make or Zapier.

## n8n

- The [IIMJobs workflow](n8n/iimjobs-new-jobs-to-google-sheets-and-slack.json) checks for new jobs at 08:00, matches rows in Google Sheets by job `id`, and sends a count to Slack. Review its search and budget before enabling it.
- The individual `n8n/<actor>.json` files append rows to Google Sheets. Repeating a run can append the same rows and charge for them again. Check the Actor’s only-new options first.

Import with *Workflows → Import from file*, then create two credentials: **Header Auth** (name `Authorization`, value `Bearer <your Apify token>`) for the HTTP Request node, and your Google Sheets (and Slack) account. Replace the sheet URL in the Google Sheets node.

## AI agents and MCP

- The [agent guide](AGENTS.md) lists Actor IDs, use cases, sample inputs, prices and call patterns. Each example states which checks were performed. Confirm the current input schema before using it.
- [`skills/daemon-data-apify-actors/SKILL.md`](skills/daemon-data-apify-actors/SKILL.md): the same catalog as a skill with frontmatter, for Claude Code, Codex and other skill-aware assistants.
- MCP: add `https://mcp.apify.com/?tools=data_daemon/iimjobs-jobs-scraper,data_daemon/india-ipo-tracker` (any list of our Actor names) to your MCP client, with OAuth or the header `Authorization: Bearer <APIFY_TOKEN>`. See [Apify's MCP documentation](https://docs.apify.com/mcp).

Ready MCP addresses, with setup, prices and sample questions:

| Address | Tools |
|---|---|
| [Real estate data](mcp/real-estate-data/README.md) | 12 Actors: listings in Spain, Italy, Portugal, Germany, France, Poland, Romania, Brazil and India, the Dubai and Abu Dhabi registers, US county auctions |
| [India filings and IPO data](mcp/india-filings-ipo-data/README.md) | NSE and BSE filings, IPO subscription, dates and stock fundamentals |
| [India Jobs MCP](mcp/india-jobs-mcp/README.md) | 5 tools over ten Indian job boards |
| [One Actor each](mcp/README.md) | A registry entry for each of the 52 Actors |

## Pricing

You pay per result, on your Apify bill. Platform compute is included, except on India Jobs MCP and India Jobs Feed, which use a little platform time. The [price list for all 52 Actors](AGENTS.md#11-prices-read-from-each-actors-live-pricing-on-2027-01-01) was checked against the Store on January 1, 2027. Examples include $0.20 per 1,000 TikTok videos and $20 per 1,000 full stock profiles on Tickertape. Many Actors add $0.001 per run. The Store page shows the price for your Apify plan.

Apify's Free plan includes $5 of usage a month. For a first try, set a small row limit: `maxResults`, `maxItems` or `maxJobs`, depending on the Actor. Some examples here ask for a few hundred rows and cost up to about $1.

## Support

Bug or missing field? Open an issue on the actor's *Issues* tab on Apify (fastest) or here. A quick review on the actor page helps other users find it.

MIT licensed. Published by [Daemon Data](https://datadmon.github.io/about/), which earns money when you run these Actors. Not affiliated with the websites, portals, exchanges and public authorities named here.
