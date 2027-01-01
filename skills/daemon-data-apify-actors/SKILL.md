---
name: daemon-data-apify-actors
description: "Export public TikTok videos, Instagram profiles, Threads posts, Indian job boards (Naukri, IIMJobs, Hirist, foundit, Instahyre, Shine, Cutshort, Apna, WorkIndia, Unstop, a ten-board feed and MCP server), company career sites (Workday, Greenhouse, Lever, Ashby, SmartRecruiters, Oracle Recruiting Cloud), Jobgether, Welcome to the Jungle, Get on Board, Gupy and OnlineJobs.ph jobs, NSE and BSE filings, Indian IPO dates and subscription, Tickertape fundamentals, HKEX filings, Indian MCA company data and new registrations, US import records, UK Gazette insolvency, Saudi Etimad tenders, Dubai and Abu Dhabi property registers, property listings (Idealista, Fotocasa, ImmoScout24, Bien'ici, Otodom, Storia, Imovirtual, Magicbricks, Zap Imóveis), US county foreclosure auctions, Luma events, podcast transcripts, Instagram Reels, TikTok and Facebook video transcripts, ElevenLabs speech, company domains, ChatGPT product feeds, Python/DuckDB code. Use for queries and comparisons on Apify."
author: Daemon Data
author_url: https://apify.com/data_daemon
license: MIT
metadata:
  version: "2.3"
  category: data-extraction
  keywords: "apify, tiktok, instagram, threads, naukri, iimjobs, hirist, foundit, instahyre, shine, cutshort, apna, workindia, unstop, india-jobs, mcp, workday, greenhouse, lever, ashby, oracle-hcm, jobgether, welcome-to-the-jungle, getonbrd, gupy, onlinejobs-ph, nse, bse, ipo-gmp, tickertape, hkex, ccass, mca, cin, importyeti, uk-gazette, insolvency, etimad, dubai-land-department, ejari, abu-dhabi, idealista, fotocasa, immobilienscout24, bienici, otodom, storia, imovirtual, magicbricks, zap-imoveis, realforeclose, realtaxdeed, luma, podcast-transcript, instagram-reels-transcript, tiktok-transcript, elevenlabs, text-to-speech, company-domain, chatgpt-product-feed, python, duckdb"
---

# Daemon Data Actors on Apify

Disclosure: the author of this skill publishes the Actors it routes to (`data_daemon/*` on Apify Store). They are pay-per-event; no referral parameters are used.

The [agent guide](../../AGENTS.md) covers the same 52 Actors and includes input and output fields. Check [Apify Store](https://apify.com/data_daemon) for the full catalog.

**Prices** below were read from each Actor's live pricing on 2027-01-01. They are the list prices on Apify's Free and Starter plans; Scale plans pay 15% less and Business plans and above 30% less (Idealista and the ElevenLabs voice list cost the same on every plan). "+ $0.001 start" is Apify's run-start event, counted per GB of run memory. The Actor's Store page always shows the price for the user's plan. Rows that filters, only-new mode or skip lists leave out are not charged.

## Which Actor

### Jobs in India

| The user wants | Actor | Price | Not for |
|---|---|---|---|
| Naukri.com jobs: salary in LPA, experience, skills, applicants, views, AmbitionBox rating; whole-board daily export | `data_daemon/naukri-jobs-scraper` | $0.0008 per job, details included, + $0.001 start | Recruiter names or contact details (not collected) |
| Management, MBA, finance, consulting, CA/CFA, sales and HR roles (IIMJobs) | `data_daemon/iimjobs-jobs-scraper` | $0.005 per job, description included, + $0.001 start (since 2026-12-03) | Tech roles (use Hirist) |
| Software, data, DevOps and product-tech roles (Hirist.tech) | `data_daemon/hirist-jobs-scraper` | $0.005 per job, description included, + $0.001 start (since 2026-12-03) | Non-tech roles (use IIMJobs) |
| foundit.in (Monster India) jobs in every function: freshers, sales, BPO, nursing, accounting; applicant and view counts | `data_daemon/foundit-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | Senior management and MBA roles (IIMJobs goes deeper) |
| Tech jobs at Indian product companies and startups with company headcount and size band (Instahyre) | `data_daemon/instahyre-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | Salary or applicant counts (the site does not publish them) |
| Shine.com jobs by keyword and city with salary range, skills, industry | `data_daemon/shine-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | A newest-first whole-board export (an empty search is not sorted by date); recruiter contact fields |
| Startup and tech jobs on Cutshort with salary range, remote policy, company stage | `data_daemon/cutshort-jobs-scraper` | $0.0008 per job + $0.001 start | Names of recruiters or company team members |
| Entry-level and frontline jobs on Apna (telecaller, delivery, sales, field); full-board export | `data_daemon/apna-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | Recruiter names, phone numbers or e-mail addresses |
| WorkIndia blue-collar jobs with monthly salary range, locality and PIN | `data_daemon/workindia-jobs-scraper` | $0.0008 per job + $0.001 start | Experience filters; normalised gender or work-arrangement values (copied as the employer wrote them) |
| Unstop jobs, internships, hackathons, competitions, quizzes, workshops, scholarships | `data_daemon/unstop-scraper` | $0.0015 per listing + $0.001 start | Candidate or participant data |
| One search over ten Indian boards in one schema, cross-board duplicates folded | `data_daemon/india-jobs-feed` | No fee of its own (a little platform usage); each board Actor charges its own per-job price | LinkedIn or Indeed (not included); a single board (call that board's Actor) |
| An AI agent searching those ten boards over MCP (tools `search_jobs`, `search_all_boards`, `new_jobs_since`, `list_boards`) | `data_daemon/india-jobs-mcp` | The server charges nothing; each board's per-job price applies, plus Standby platform usage | Large exports (at most 100 jobs per board per call; use India Jobs Feed or the board Actor) |

### Jobs elsewhere

| The user wants | Actor | Price | Not for |
|---|---|---|---|
| Jobs from company career sites on Workday, Greenhouse, Lever, Ashby and SmartRecruiters in one schema; cross-company search over a built-in list of about 10,600 employers | `data_daemon/career-site-jobs-scraper` | $0.001 per job, description included, + $0.001 start | Oracle Recruiting Cloud sites (use the Oracle Actor); employers not on the list unless their URL is given |
| Every open job on one employer's Oracle Recruiting Cloud / Fusion HCM site (`*.oraclecloud.com/hcmUI/CandidateExperience/...`) | `data_daemon/oracle-hcm-jobs-scraper` | $0.005 per job, details included, + $0.001 start (since 2026-12-03) | Workday, Greenhouse, Lever, Ashby, SmartRecruiters (use Career Site Jobs API) |
| Remote jobs on Jobgether with the countries a job is open to, salary when shown, apply link | `data_daemon/jobgether-jobs-scraper` | $0.0008 per job + $0.001 start | Hybrid or on-site jobs; recruiter contact details |
| Welcome to the Jungle public jobs (France-focused board, including postings abroad) | `data_daemon/welcome-to-the-jungle-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | The separate Otta/US/UK matching inventory; salary benchmarks (employer-entered units vary) |
| Get on Board LATAM tech jobs with monthly USD salary and country eligibility | `data_daemon/getonbrd-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | Candidate profiles; annual or local-currency salary |
| Brazilian jobs (vagas) on the Gupy portal by keyword, state and city | `data_daemon/gupy-jobs-scraper` | $0.0008 per job, description included, + $0.001 start | Salaries (the portal does not show them) |
| OnlineJobs.ph remote and virtual-assistant jobs with wage parsed to min/max/currency/period | `data_daemon/onlinejobs-ph-scraper` | $0.002 per job + $0.001 start (since 2026-12-07) | Employer contact details (not on public pages) |

### Markets and listed companies

| The user wants | Actor | Price | Not for |
|---|---|---|---|
| NSE filings: announcements, corporate actions, board meetings, bulk/block deals, credit ratings, shareholding, insider trading, takeover disclosures, quarterly results as numbers | `data_daemon/nse-corporate-announcements` | $0.005 per row (since 2026-12-07) | Prices or a push stream (it is a polled feed); BSE-only filings |
| BSE filings: announcements, corporate actions, board meetings, results calendar, bulk/block deals | `data_daemon/bse-corporate-announcements` | $0.003 per row | Credit ratings, shareholding or insider trading (the NSE Actor has them) |
| Indian mainboard and SME IPOs, QIB, NII and retail subscription, calendar and listing gains | `data_daemon/india-ipo-tracker` | $0.005 per report row and $0.015 per optional IPO detail page | On 27 December 2026 the 40 live IPOs had no rupee premiums. If the user needs quotes only, use `{"reports":["gmp"],"requireGmp":true,"maxItems":20}`. It can return zero rows at no Actor fee. Preserve the last dated export. Leave the filter off for dates, subscription and other reports. |
| NSE/BSE index constituents, a ratio screener, full fundamentals profiles (Tickertape) | `data_daemon/tickertape-stocks-scraper` | $0.002 per index or screener row; $0.02 per full profile (`fullProfile`) | Intraday tick data, derivatives, mutual fund NAVs |
| HKEX announcements, director and substantial-shareholder dealings, CCASS shareholding by participant | `data_daemon/hkex-news-filings` | $0.003 per announcement or dealing row; $0.001 per CCASS row | Prices and turnover; document text; CCASS history older than 12 months |

### Companies, trade and public records

| The user wants | Actor | Price | Not for |
|---|---|---|---|
| Indian company by CIN or name (MCA): status, capital, registered office, company e-mail, directors with DIN; watchlist of changes | `data_daemon/india-company-data` | $0.003 per company + $0.001 start; not-found free | LLPs (not covered yet); directors' phone numbers or personal e-mail |
| Newly incorporated Indian companies by date: CIN, type, RoC, state, activity, capital | `data_daemon/india-new-company-registrations` | $0.003 per company + $0.001 start | Director names (not collected); complete LLP coverage |
| Company name to official domain and website with a confidence score; domain to LinkedIn page and social links | `data_daemon/company-domain-finder` | $0.0006 per company found + $0.001 start; not-found free | People, e-mail addresses or phone numbers; small local businesses that appear in no public company index |
| US import records (ImportYeti): bills of lading per importer or supplier, or a company profile with top suppliers | `data_daemon/importyeti-scraper` | $0.002 per shipment; $0.01 per company profile; + $0.001 start | Air and land shipments; imports into other countries |
| UK insolvency notices from The Gazette: winding-up petitions, orders, administrations, liquidations, creditor meetings | `data_daemon/uk-gazette-insolvency-notices` | $0.002 per notice + $0.003 per structured record (`includeLinkedData`) | Companies House filings |
| Saudi government tenders and award results from Etimad | `data_daemon/saudi-etimad-tenders` | $0.003 per tender + $0.007 per detail page (`includeDetails`) | Tenders outside the Etimad portal |

### Real estate

| The user wants | Actor | Price | Not for |
|---|---|---|---|
| Dubai registered sales (incl. off-plan), mortgages and gifts from the DLD register, AED value, price per sqm | `data_daemon/dubai-property-transactions` | $0.002 per transaction (since 2026-11-29) | Listings or asking prices; rent contracts; other emirates |
| Dubai registered rent contracts (Ejari): annual rent, rent per sqm, new vs renewed | `data_daemon/dubai-rent-contracts` | $0.002 per row (since 2026-12-07) | Tenant or landlord names; asking rents |
| Dubai development projects (DLD register): developer, status, value, escrow, % completed; registered developers | `data_daemon/dubai-real-estate-projects` | $0.005 per record | Unit-level sales (use the DLD transactions Actor); projects outside the current-year register |
| Abu Dhabi property sales from ADREC market data since 2019 | `data_daemon/abu-dhabi-property-transactions` | $0.002 per sale (since 2026-11-29) | Mortgages, gifts, leases or rents; buyer or seller names |
| Indian property listings on Magicbricks: price, price per sq ft, BHK, locality, project | `data_daemon/magicbricks-property-scraper` | $0.001 per listing + $0.001 start | Owner or agent phone numbers; registered sale prices |
| Brazilian property listings on Zap Imóveis and VivaReal: price, condo fee, IPTU, area, coordinates | `data_daemon/zap-imoveis-vivareal-scraper` | $0.001 per listing + $0.001 start | Registered sale prices (listings carry asking prices) |
| Idealista listings in Spain, Italy and Portugal: price, price cuts, area, rooms, floor, coordinates, agency or private owner | `data_daemon/idealista-scraper` | $0.0005 per listing, or $0.001 with bathrooms, condition and other features (`includeFeatures`), + $0.001 start; the same on every plan | Phone numbers and names of private owners; sold prices; the address of a single listing |
| Fotocasa listings in Spain: price, price cuts, area, bedrooms, address, coordinates, full description | `data_daemon/fotocasa-property-scraper` | $0.001 per listing, or $0.002 with `includeDetails`, + $0.001 start | Phone numbers and names of private owners; sold prices; the address of a single listing |
| ImmoScout24 listings in Germany: price or cold rent, area, rooms, address, coordinates; warm rent, deposit and energy data with details | `data_daemon/immobilienscout24-property-scraper` | $0.001 per listing, or $0.002 with `includeDetails`, + $0.001 start | Austria and Switzerland; names of private advertisers and phone numbers; sold prices |
| Bien'ici listings in France: price or rent, fees, area, rooms, energy class (DPE), description, coordinates, agency | `data_daemon/bienici-scraper` | $0.0015 per listing, details included, + $0.001 start | Phone numbers and e-mail addresses; sold prices; the address of a single listing |
| Listings from Otodom (Poland), Storia (Romania) and Imovirtual (Portugal) in one schema: price, price per sqm, area, rooms, floor, address, agency, dates | `data_daemon/otodom-storia-imovirtual-scraper` | $0.001 per listing, or $0.002 with `includeDetails` (description, coordinates, year built), + $0.001 start | Several portals in one run (one `portal` per run); names of private owners and phone numbers; sold prices |
| US county foreclosure, tax deed and Ohio sheriff sale auctions on the RealForeclose and RealTaxDeed platform (183 county sites in FL, OH, CO, AZ, NJ): sale day, case number, address, opening bid, status, sold amount | `data_daemon/realforeclose-realtaxdeed-auctions` | $0.005 per row; free quote with `estimateOnly` | Counties outside those 183 sites; placing bids; title or lien research |

### Events, media and tools

| The user wants | Actor | Price | Not for |
|---|---|---|---|
| Luma (lu.ma) events by city, category, keyword or organiser calendar: dates, venue, tickets, hosts | `data_daemon/luma-events-scraper` | $0.0015 per event, details included, + $0.001 start | Attendee or guest lists (never collected) |
| Podcast transcripts from a show name, Apple Podcasts or Spotify link, RSS feed or audio/video file link | `data_daemon/podcast-transcript-api` | $0.0025 per audio minute (fast model), $0.005 (accurate model), $0.005 per publisher transcript; + $0.001 start | YouTube or web page links (returned with a note, not charged); Instagram, TikTok or Facebook videos (use Reels Transcript) |
| Compare public TikTok videos by plays, dates, likes, comments, shares and saves | `data_daemon/tiktok-profile-scraper` | $0.0002 per video, $0.0005 per profile row. In `both` mode both kinds are billed. | Private accounts, comment text or follower lists |
| Compare Instagram profiles, follower counts and recent public post interactions, including collaborations | `data_daemon/instagram-profile-scraper` | $0.00029 per delivered profile, including the post sample and combined report. | A full post archive, private profiles or a list of people who follow an account |
| Find public Threads posts by keyword, username or post URL and track changes in public counts | `data_daemon/threads-scraper` | $0.00029 per distinct delivered post. A repeated search can incur charges again. | Private posts, a complete history or the contents of every reply |
| Transcripts of public Instagram Reels, TikTok and Facebook videos from links or an Apify scraper dataset (Instagram Reel Scraper, TikTok and Facebook scrapers): text, timestamped segments, SRT, opening hook, post metadata | `data_daemon/reels-transcript-api` | $0.004 per audio minute (fast model), $0.008 (accurate model); + $0.001 start; no-speech, music and failed links free | YouTube links, private posts and stories (returned with an error, not charged); text shown on screen |
| SpyFu's SEO and Google Ads estimates for a list of domains: organic keywords, clicks and value, paid keywords, estimated monthly ad budget, competitors; monthly history and top keywords in the full report | `data_daemon/spyfu-seo-ppc-scraper` | $0.003 per domain with data (overview), $0.006 (full report); + $0.001 start; domains without data free | Keyword research by keyword, backlinks, or more than five keywords or competitors per domain |
| A ChatGPT Business Hub product feed (CSV / JSONL) from a Google Merchant feed, WooCommerce store, sitemap or product pages, checked against the spec | `data_daemon/chatgpt-product-feed-generator` | $0.001 per product row | Uploading the feed (the user uploads the file); Shopify storefront JSON (pass the store's Google Shopping feed or sitemap) |
| ElevenLabs text to speech with the user's own ElevenLabs API key: one MP3 per text, batch or dataset row; search in the Voice Library without a key | `data_daemon/elevenlabs-text-to-speech-api` | $0.002 per 1,000 characters; $0.0005 per voice listed; + $0.001 start; ElevenLabs bills its own credits separately | Speech without an ElevenLabs key (only the voice search works without one); speech to text (use the transcript Actors) |
| Run Python (pandas) or DuckDB SQL on rows from the request or an Apify Dataset; post-process another Actor's results | `data_daemon/python-code-runner` | $0.002 per run incl. the first 10 s; $0.002 per further 10 s per GB; + $0.001 start | Jobs over 15 minutes, GPU work, code that needs the run's Apify token (withheld on purpose) |

If the request fits none of these, say so instead of picking the nearest Actor.

## Workflow

1. **Pick the Actor** from the tables. For a company careers page, look at the URL: `oraclecloud.com/hcmUI/CandidateExperience` goes to the Oracle Actor; Workday, Greenhouse, Lever, Ashby and SmartRecruiters URLs go to Career Site Jobs API. Other platforms are not covered.
2. **Read the live input schema** before building the input (field names, enums and defaults can change):
   `GET https://api.apify.com/v2/acts/data_daemon~<name>/builds/default` → `data.inputSchema` (JSON string), or `apify actors info data_daemon/<name> --input`.
3. **Estimate cost and apply a cap.** Count start units and variable events, including paid details, profile lookups and transcript minutes. Examples include Gazette linked data, Etimad details, IPO details, Tickertape profiles, ImportYeti profiles and the accurate transcript model. Check the current Store rate and the applicable row limit. State the estimate when it is above about $1. For IIMJobs and Hirist, `allJobs` ignores `maxJobsPerQuery`. Use a positive `maxJobs` and set the platform spending cap. An explicit IIMJobs whole-board date range can reach 10,000 jobs, $50 plus the start charge at list price. For Dubai transactions, Dubai rents, Abu Dhabi sales, US county auctions, NSE filings and Etimad tenders, use the exact boolean `"estimateOnly": true` to request a free quote. A typo can start a paid run.
   - Start a quote asynchronously and keep the run ID. Expect zero dataset rows. On success read `GET /v2/key-value-stores/{defaultKeyValueStoreId}/records/ESTIMATE`, using `ESTIMATE.json` for Abu Dhabi. With MCP, call `get-key-value-store-record` with `runId` and `recordKey` and read `value`. See [the read-only commands](../../README.md#read-a-quote-before-you-order).
   - Verify dates, scope, currency, cap, any missing counts and any upper bound. A missing or incomplete quote leaves the total unknown. A quote’s `readyInput` is for a separate paid run and may have no row limit. Review it with the spending cap before buying.
4. **Run**:
   ```bash
   curl -sS -X POST "https://api.apify.com/v2/acts/data_daemon~<name>/run-sync-get-dataset-items?clean=1" \
     -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" -d '<input json>'
   ```
   `&format=csv&fields=a,b.c` for CSV; the call waits up to 300 s. For bigger runs: `POST /v2/acts/data_daemon~<name>/runs`, poll `GET /v2/actor-runs/{runId}`, read `GET /v2/datasets/{datasetId}/items`. Via Apify's MCP server: `https://mcp.apify.com/?tools=data_daemon/<name>` with `Authorization: Bearer <token>`; for a theme use the [real estate](../../mcp/real-estate-data/README.md) or the [India filings and IPO](../../mcp/india-filings-ipo-data/README.md) address.
   For a pay-per-event batch in MCP, [set `callOptions.maxTotalChargeUsd` on `call-actor`](../../mcp/README.md#set-a-dollar-limit-for-one-order) and keep the Actor input’s row limit. The dedicated `data_daemon--india-company-data` tool accepts [one lookup](../../mcp/README.md#look-up-one-indian-company) and returns a response body. Use a batch for a CIN list or watchlist.
5. **Validate the results.** Check run status, early stops and source warnings before treating an empty response as an empty market. Match jobs by board and job ID. Preserve distinct property rows. A Dubai `transactionNumber` can repeat across sales, and multiple Abu Dhabi sales can have identical public fields. Use `transactionGroup: "sales"` for Dubai sold prices, use non-overlapping date ranges and keep the original row position within each file. See the [UAE example](../../examples/uae-property-sales/). Check locations and sources against the request. Report sample sizes and the count of disclosed salaries. Leave hidden salaries blank.

Two Actors also answer without a run:
- **India Jobs MCP**: MCP server URL `https://data-daemon--india-jobs-mcp.apify.actor/mcp` (Streamable HTTP, `Authorization: Bearer <token>`).
- **India Company Data**: `GET https://data-daemon--india-company-data.apify.actor/company/<CIN>` or `/search?name=<registered name>` with the same header.

## Daily feeds

Only-new mode uses delivery history in the user’s account. A skipped record incurs no result charge. A start charge can still apply. Keep runs sequential within a history. For IIMJobs and Hirist, a three-day overlap captures postings added after the previous morning’s search. On OnlineJobs.ph check the reported coverage window before assuming a daily search covered the full day. After a timeout, check the existing dataset and any IDs missing from history before retrying. Look up the appropriate switch below.

- `onlyNewSinceLastRun`: Naukri, IIMJobs, Hirist, foundit, Instahyre, Shine, Cutshort, Apna, WorkIndia, Unstop, India Jobs Feed, Career Site Jobs API, Oracle, Jobgether, Welcome to the Jungle, Gupy, OnlineJobs.ph, Luma, Gazette, ImportYeti, Magicbricks, Zap Imóveis, Idealista, Fotocasa, ImmoScout24, Bien'ici, Otodom/Storia/Imovirtual, new company registrations, podcast transcripts.
- `onlyNew`: NSE, BSE, HKEX, Etimad, Dubai transactions, Dubai rent contracts, Dubai projects, Abu Dhabi, Get on Board, Reels transcripts.
- `onlyChanged`: India Company Data (watchlist mode).

Explicit exclusions: `skipJobIds` (Naukri, IIMJobs, Hirist, foundit, Instahyre, Apna, Shine, Oracle, Career Site Jobs API, Jobgether, Welcome to the Jungle), `skipIds` (Cutshort, Unstop, WorkIndia, Gupy, OnlineJobs.ph, Get on Board, ImportYeti, Magicbricks, Zap Imóveis, Idealista, Fotocasa, ImmoScout24, Bien'ici, Otodom/Storia/Imovirtual, new company registrations), `skipEventIds` (Luma). Ready scripts in this repository: `examples/only-new-jobs/` (Python, Node) and `n8n/iimjobs-new-jobs-to-google-sheets-and-slack.json`. Do not run two copies of the same feed at once.

## Minimal inputs

The 52 sample inputs were checked against the deployed schemas on 1 January 2027. The schema check did not start any runs. Check the current build before sending a request.

| Actor | Input |
|---|---|
| `naukri-jobs-scraper` | `{"queries":["data analyst"],"maxJobsPerQuery":20}` |
| `iimjobs-jobs-scraper` | `{"queries":["product manager"],"maxJobsPerQuery":20}` |
| `hirist-jobs-scraper` | `{"queries":["python developer"],"maxJobsPerQuery":20}` |
| `foundit-jobs-scraper` | `{"queries":["data analyst"],"maxJobsPerQuery":20}` |
| `instahyre-jobs-scraper` | `{"queries":["python"],"maxJobsPerQuery":20}` |
| `shine-jobs-scraper` | `{"searchTerms":["python"],"maxJobsPerSearch":20}` |
| `cutshort-jobs-scraper` | `{"categories":["Python"],"maxResults":20}` |
| `apna-jobs-scraper` | `{"searchTerms":["telecaller"],"maxJobsPerSearch":20}` |
| `workindia-jobs-scraper` | `{"cities":["Mumbai"],"maxResults":20}` |
| `unstop-scraper` | `{"opportunityTypes":["jobs","internships"],"maxResultsPerSearch":20}` |
| `india-jobs-feed` | `{"keywords":["data analyst"],"postedWithinDays":7,"maxJobsPerBoard":10}` |
| `india-jobs-mcp` | `{"tool":"search_jobs","board":"hirist","keywords":"python developer","max":10}` |
| `career-site-jobs-scraper` | `{"careerSiteUrls":["https://boards.greenhouse.io/airbnb"],"maxJobsPerSite":20}` |
| `oracle-hcm-jobs-scraper` | `{"careerSiteUrls":["https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/requisitions"],"maxJobsPerSite":20}` |
| `jobgether-jobs-scraper` | `{"keywords":["python"],"maxResults":20}` |
| `welcome-to-the-jungle-jobs-scraper` | `{"queries":["python"],"maxJobs":20}` |
| `getonbrd-jobs-scraper` | `{"categories":["programming"],"maxItems":20}` |
| `gupy-jobs-scraper` | `{"searchTerms":["analista de dados"],"maxResultsPerSearch":20}` |
| `onlinejobs-ph-scraper` | `{"keywords":["virtual assistant"],"maxResults":20}` |
| `nse-corporate-announcements` | `{"reports":["announcements"],"daysBack":2,"maxItems":50}` |
| `bse-corporate-announcements` | `{"reports":["announcements"],"daysBack":2,"maxItems":50}` |
| `india-ipo-tracker` | `{"reports":["currentIpos"],"maxItems":20}` |
| `tickertape-stocks-scraper` | `{"mode":"index","indexSid":"NIFTY 50"}` |
| `hkex-news-filings` | `{"reports":["announcements"],"daysBack":1,"maxItems":50}` |
| `india-company-data` | `{"cins":["L22210MH1995PLC084781"]}` |
| `india-new-company-registrations` | `{"recentDates":1,"maxResults":25}` |
| `company-domain-finder` | `{"companyNames":["Stripe","Siemens"]}` |
| `importyeti-scraper` | `{"companies":["walmart"],"output":"shipments","maxResults":50}` |
| `uk-gazette-insolvency-notices` | `{"noticeTypes":["2450"],"publishedWithinDays":7,"maxItems":40}` |
| `saudi-etimad-tenders` | `{"publishedWithin":"7d","maxItems":50}` |
| `dubai-property-transactions` | `{"daysBack":7,"transactionGroup":"sales","maxItems":100}` |
| `dubai-rent-contracts` | `{"daysBack":7,"usage":"residential","maxItems":100}` |
| `dubai-real-estate-projects` | `{"dataset":"projects","status":"active","maxItems":50}` |
| `abu-dhabi-property-transactions` | `{"daysBack":30,"maxItems":100}` |
| `magicbricks-property-scraper` | `{"cities":["Mumbai"],"transactionType":"sale","maxResults":20}` |
| `zap-imoveis-vivareal-scraper` | `{"locations":["São Paulo, SP"],"business":"sale","maxResults":20}` |
| `idealista-scraper` | `{"country":"es","transaction":"sale","locations":["Madrid"],"maxResults":20}` |
| `fotocasa-property-scraper` | `{"transaction":"sale","propertyTypes":["apartment"],"locations":["Madrid"],"maxResults":20}` |
| `immobilienscout24-property-scraper` | `{"transaction":"rent","propertyTypes":["apartment"],"locations":["Berlin"],"maxResults":20}` |
| `bienici-scraper` | `{"transaction":"sale","propertyTypes":["apartment"],"locations":["Lyon"],"maxResults":20}` |
| `otodom-storia-imovirtual-scraper` | `{"portal":"otodom","transaction":"sale","propertyTypes":["apartment"],"locations":["Warszawa"],"maxResults":20}` |
| `realforeclose-realtaxdeed-auctions` | `{"counties":["Orange FL foreclosure"],"daysBack":0,"daysAhead":7,"status":"upcoming","maxItems":20}` |
| `luma-events-scraper` | `{"cities":["London"],"maxEvents":20}` |
| `podcast-transcript-api` | `{"podcasts":["https://podcasts.apple.com/us/podcast/up-first-from-npr/id1222114325"],"episodesPerPodcast":1}` |
| `tiktok-profile-scraper` | `{"profiles":["nasa"],"maxVideosPerProfile":5,"sortBy":"newest","output":"videos"}` |
| `instagram-profile-scraper` | `{"profiles":["marvel","marvelstudios"],"maxProfiles":2}` |
| `threads-scraper` | `{"profiles":["nasa","netflix"],"maxPosts":8}` |
| `reels-transcript-api` | `{"urls":["https://www.instagram.com/reel/DKuRMDEsbYB/"],"maxItems":10}` |
| `spyfu-seo-ppc-scraper` | `{"domains":["shopify.com","hubspot.com","apify.com"],"mode":"overview","countryCode":"US"}` |
| `chatgpt-product-feed-generator` | `{"merchantFeedUrls":["https://datadmon.github.io/data/samples/google-merchant-sample-feed.xml"],"maxItems":20}` |
| `elevenlabs-text-to-speech-api` | `{"voiceSearch":"calm narrator","maxVoices":20}` |
| `python-code-runner` | `{"rows":[{"category":"a","price":2,"qty":3},{"category":"b","price":5,"qty":1}],"sql":"SELECT category, sum(price * qty) AS total FROM rows GROUP BY category"}` |
