# AGENTS.md - Daemon Data actors on Apify

This guide covers the 52 Daemon Data Actors in Apify Store on 1 January 2027, for agents, coding assistants and MCP clients. See the [Store](https://apify.com/data_daemon) for the current public catalog. Section 1.1 lists prices. Inputs marked verified returned data on the date shown, or on 18 October 2026 when no date appears. Section 3.13 contains smaller examples checked against input schemas only.

## 1. Which actor

**Jobs in India**

| The user wants | Use | Not for |
|---|---|---|
| Naukri.com jobs: salary in LPA, experience, skills, applicants, views, AmbitionBox rating; whole-board daily export | `data_daemon/naukri-jobs-scraper` | Recruiter names or contact details (not collected) |
| Management, MBA, finance, consulting, CA/CFA, sales and HR roles (IIMJobs) | `data_daemon/iimjobs-jobs-scraper` | Tech roles (use Hirist) |
| Software, data, DevOps and product-tech roles (Hirist.tech) | `data_daemon/hirist-jobs-scraper` | Non-tech roles (use IIMJobs) |
| foundit.in (Monster India) jobs in every function: freshers, sales, BPO, nursing, accounting; applicant and view counts | `data_daemon/foundit-jobs-scraper` | Senior management and MBA roles (IIMJobs goes deeper) |
| Tech jobs at Indian product companies and startups with company headcount and size band (Instahyre) | `data_daemon/instahyre-jobs-scraper` | Salary or applicant counts (the site does not publish them) |
| Shine.com jobs by keyword and city with salary range, skills, industry | `data_daemon/shine-jobs-scraper` | A newest-first whole-board export (an empty search is not sorted by date); recruiter contact fields |
| Startup and tech jobs on Cutshort with salary range, remote policy, company stage | `data_daemon/cutshort-jobs-scraper` | Names of recruiters or company team members |
| Entry-level and frontline jobs on Apna (telecaller, delivery, sales, field); full-board export | `data_daemon/apna-jobs-scraper` | Recruiter names, phone numbers or e-mail addresses |
| WorkIndia blue-collar jobs with monthly salary range, locality and PIN | `data_daemon/workindia-jobs-scraper` | Experience filters; normalised gender or work-arrangement values (copied as the employer wrote them) |
| Unstop jobs, internships, hackathons, competitions, quizzes, workshops, scholarships | `data_daemon/unstop-scraper` | Candidate or participant data |
| One search over ten Indian boards in one schema, cross-board duplicates folded | `data_daemon/india-jobs-feed` | LinkedIn or Indeed (not included); a single board (call that board's Actor) |
| An AI agent searching those ten boards over MCP (tools `search_jobs`, `search_all_boards`, `new_jobs_since`, `list_boards`) | `data_daemon/india-jobs-mcp` | Large exports (at most 100 jobs per board per call; use India Jobs Feed or the board Actor) |

**Jobs elsewhere**

| The user wants | Use | Not for |
|---|---|---|
| Jobs from company career sites on Workday, Greenhouse, Lever, Ashby and SmartRecruiters in one schema; cross-company search over a built-in list of about 10,600 employers | `data_daemon/career-site-jobs-scraper` | Oracle Recruiting Cloud sites (use the Oracle Actor); employers not on the list unless their URL is given |
| Every open job on one employer's Oracle Recruiting Cloud / Fusion HCM site (`*.oraclecloud.com/hcmUI/CandidateExperience/...`) | `data_daemon/oracle-hcm-jobs-scraper` | Workday, Greenhouse, Lever, Ashby, SmartRecruiters (use Career Site Jobs API) |
| Remote jobs on Jobgether with the countries a job is open to, salary when shown, apply link | `data_daemon/jobgether-jobs-scraper` | Hybrid or on-site jobs; recruiter contact details |
| Welcome to the Jungle public jobs (France-focused board, including postings abroad) | `data_daemon/welcome-to-the-jungle-jobs-scraper` | The separate Otta/US/UK matching inventory; salary benchmarks (employer-entered units vary) |
| Get on Board LATAM tech jobs with monthly USD salary and country eligibility | `data_daemon/getonbrd-jobs-scraper` | Candidate profiles; annual or local-currency salary |
| Brazilian jobs (vagas) on the Gupy portal by keyword, state and city | `data_daemon/gupy-jobs-scraper` | Salaries (the portal does not show them) |
| OnlineJobs.ph remote and virtual-assistant jobs with wage parsed to min/max/currency/period | `data_daemon/onlinejobs-ph-scraper` | Employer contact details (not on public pages) |

**Markets and listed companies**

| The user wants | Use | Not for |
|---|---|---|
| NSE filings: announcements, corporate actions, board meetings, bulk/block deals, credit ratings, shareholding, insider trading, takeover disclosures, quarterly results as numbers | `data_daemon/nse-corporate-announcements` | Prices or a push stream (it is a polled feed); BSE-only filings |
| BSE filings: announcements, corporate actions, board meetings, results calendar, bulk/block deals | `data_daemon/bse-corporate-announcements` | Credit ratings, shareholding or insider trading (the NSE Actor has them) |
| Indian mainboard and SME IPOs, QIB, NII and retail subscription, calendar and listing gains | `data_daemon/india-ipo-tracker` | Unavailable rupee premiums, non-Indian IPOs and secondary-market prices |
| NSE/BSE index constituents, a ratio screener, full fundamentals profiles (Tickertape) | `data_daemon/tickertape-stocks-scraper` | Intraday tick data, derivatives, mutual fund NAVs |
| HKEX announcements, director and substantial-shareholder dealings, CCASS shareholding by participant | `data_daemon/hkex-news-filings` | Prices and turnover; document text; CCASS history older than 12 months |

**Companies, trade and public records**

| The user wants | Use | Not for |
|---|---|---|
| Indian company by CIN or name (MCA): status, capital, registered office, company e-mail, directors with DIN; watchlist of changes | `data_daemon/india-company-data` | LLPs (not covered yet); directors' phone numbers or personal e-mail |
| Newly incorporated Indian companies by date: CIN, type, RoC, state, activity, capital | `data_daemon/india-new-company-registrations` | Director names (not collected); complete LLP coverage |
| Company name to official domain and website with a confidence score; domain to LinkedIn page and social links | `data_daemon/company-domain-finder` | People, e-mail addresses or phone numbers; small local businesses that appear in no public company index |
| US import records (ImportYeti): bills of lading per importer or supplier, or a company profile with top suppliers | `data_daemon/importyeti-scraper` | Air and land shipments; imports into other countries |
| UK insolvency notices from The Gazette: winding-up petitions, orders, administrations, liquidations, creditor meetings | `data_daemon/uk-gazette-insolvency-notices` | Companies House filings |
| Saudi government tenders and award results from Etimad | `data_daemon/saudi-etimad-tenders` | Tenders outside the Etimad portal |

**Real estate**

| The user wants | Use | Not for |
|---|---|---|
| Dubai registered sales (incl. off-plan), mortgages and gifts from the DLD register, AED value, price per sqm | `data_daemon/dubai-property-transactions` | Listings or asking prices; rent contracts; other emirates |
| Dubai registered rent contracts (Ejari): annual rent, rent per sqm, new vs renewed | `data_daemon/dubai-rent-contracts` | Tenant or landlord names; asking rents |
| Dubai development projects (DLD register): developer, status, value, escrow, % completed; registered developers | `data_daemon/dubai-real-estate-projects` | Unit-level sales (use the DLD transactions Actor); projects outside the current-year register |
| Abu Dhabi property sales from ADREC market data since 2019 | `data_daemon/abu-dhabi-property-transactions` | Mortgages, gifts, leases or rents; buyer or seller names |
| Indian property listings on Magicbricks: price, price per sq ft, BHK, locality, project | `data_daemon/magicbricks-property-scraper` | Owner or agent phone numbers; registered sale prices |
| Brazilian property listings on Zap Imóveis and VivaReal: price, condo fee, IPTU, area, coordinates | `data_daemon/zap-imoveis-vivareal-scraper` | Registered sale prices (listings carry asking prices) |
| Idealista listings in Spain, Italy and Portugal: price, price cuts, area, rooms, floor, coordinates, agency or private owner | `data_daemon/idealista-scraper` | Phone numbers and names of private owners; sold prices; the address of a single listing |
| Fotocasa listings in Spain: price, price cuts, area, bedrooms, address, coordinates, full description | `data_daemon/fotocasa-property-scraper` | Phone numbers and names of private owners; sold prices; the address of a single listing |
| ImmoScout24 listings in Germany: price or cold rent, area, rooms, address, coordinates; warm rent, deposit and energy data with details | `data_daemon/immobilienscout24-property-scraper` | Austria and Switzerland; names of private advertisers and phone numbers; sold prices |
| Bien'ici listings in France: price or rent, fees, area, rooms, energy class (DPE), description, coordinates, agency | `data_daemon/bienici-scraper` | Phone numbers and e-mail addresses; sold prices; the address of a single listing |
| Listings from Otodom (Poland), Storia (Romania) and Imovirtual (Portugal) in one schema: price, price per sqm, area, rooms, floor, address, agency, dates | `data_daemon/otodom-storia-imovirtual-scraper` | Several portals in one run (one `portal` per run); names of private owners and phone numbers; sold prices |
| US county foreclosure, tax deed and Ohio sheriff sale auctions on the RealForeclose and RealTaxDeed platform (183 county sites in FL, OH, CO, AZ, NJ): sale day, case number, address, opening bid, status, sold amount | `data_daemon/realforeclose-realtaxdeed-auctions` | Counties outside those 183 sites; placing bids; title or lien research |

**Events, media and tools**

| The user wants | Use | Not for |
|---|---|---|
| Luma (lu.ma) events by city, category, keyword or organiser calendar: dates, venue, tickets, hosts | `data_daemon/luma-events-scraper` | Attendee or guest lists (never collected) |
| Podcast transcripts from a show name, Apple Podcasts or Spotify link, RSS feed or audio/video file link | `data_daemon/podcast-transcript-api` | YouTube or web page links (returned with a note, not charged); Instagram, TikTok or Facebook videos (use Reels Transcript) |
| Compare public TikTok videos by plays, dates, likes, comments, shares and saves | `data_daemon/tiktok-profile-scraper` | Private accounts, comment text or follower lists |
| Compare Instagram profiles, follower counts and recent public post interactions, including collaborations | `data_daemon/instagram-profile-scraper` | A full post archive, private profiles or a list of people who follow an account |
| Find public Threads posts by keyword, username or post URL and track changes in public counts | `data_daemon/threads-scraper` | Private posts, a complete history or the contents of every reply |
| Transcripts of public Instagram Reels, TikTok and Facebook videos from links or an Apify scraper dataset (Instagram Reel Scraper, TikTok and Facebook scrapers): text, timestamped segments, SRT, opening hook, post metadata | `data_daemon/reels-transcript-api` | YouTube links, private posts and stories (returned with an error, not charged); text shown on screen |
| SpyFu's SEO and Google Ads estimates for a list of domains: organic keywords, clicks and value, paid keywords, estimated monthly ad budget, competitors; monthly history and top keywords in the full report | `data_daemon/spyfu-seo-ppc-scraper` | Keyword research by keyword, backlinks, or more than five keywords or competitors per domain |
| A ChatGPT Business Hub product feed (CSV / JSONL) from a Google Merchant feed, WooCommerce store, sitemap or product pages, checked against the spec | `data_daemon/chatgpt-product-feed-generator` | Uploading the feed (the user uploads the file); Shopify storefront JSON (pass the store's Google Shopping feed or sitemap) |
| ElevenLabs text to speech with the user's own ElevenLabs API key: one MP3 per text, batch or dataset row; search in the Voice Library without a key | `data_daemon/elevenlabs-text-to-speech-api` | Speech without an ElevenLabs key (only the voice search works without one); speech to text (use the transcript Actors) |
| Run Python (pandas) or DuckDB SQL on rows from the request or an Apify Dataset; post-process another Actor's results | `data_daemon/python-code-runner` | Jobs over 15 minutes, GPU work, code that needs the run's Apify token (withheld on purpose) |

If the request fits none of these, say so instead of picking the nearest actor (see section 4).

### 1.1 Prices (read from each actor's live pricing on 2027-01-01)

List prices on Apify's Free and Starter plans; Scale plans pay 15% less, Business plans and above 30% less (Idealista and the ElevenLabs voice list cost the same on every plan). "+ $0.001 start" is Apify's run-start event, counted per GB of run memory. Rows that filters, only-new mode or skip lists leave out are not charged. The actor page shows the price for the user's plan.

| Actor | Actor id | Price |
|---|---|---|
| `data_daemon/naukri-jobs-scraper` | `DOYOSKHQvhLynNBd7` | $0.0008 per job, details included, + $0.001 start |
| `data_daemon/iimjobs-jobs-scraper` | `fEBnL9mUQr81TGuh4` | $0.005 per job, description included, + $0.001 start (since 2026-12-03) |
| `data_daemon/hirist-jobs-scraper` | `z2fAtS4KgvaqkK85b` | $0.005 per job, description included, + $0.001 start (since 2026-12-03) |
| `data_daemon/foundit-jobs-scraper` | `UdAJvB5H72gNbfQfM` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/instahyre-jobs-scraper` | `GMe0nzJEhMj9PV8Mb` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/shine-jobs-scraper` | `q1hOetk2h2sebleR2` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/cutshort-jobs-scraper` | `3UpZjg2ohiuXiVqsk` | $0.0008 per job + $0.001 start |
| `data_daemon/apna-jobs-scraper` | `B2p841zTWw3MlLWxy` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/workindia-jobs-scraper` | `xwVW54YeKxvNMEmaW` | $0.0008 per job + $0.001 start |
| `data_daemon/unstop-scraper` | `g822pXuHqVz1LRaxK` | $0.0015 per listing + $0.001 start |
| `data_daemon/india-jobs-feed` | `4i5PwMsrMLQ4GCFxH` | No fee of its own (a little platform usage); each board Actor charges its own per-job price |
| `data_daemon/india-jobs-mcp` | `0mCza1qIWqj6fu3uj` | The server charges nothing; each board's per-job price applies, plus Standby platform usage |
| `data_daemon/career-site-jobs-scraper` | `3HfhejYK8brznYLcG` | $0.001 per job, description included, + $0.001 start |
| `data_daemon/oracle-hcm-jobs-scraper` | `ADeJJ5VJCcUqYI87X` | $0.005 per job, details included, + $0.001 start (since 2026-12-03) |
| `data_daemon/jobgether-jobs-scraper` | `oQDt3G0SuaslWyJec` | $0.0008 per job + $0.001 start |
| `data_daemon/welcome-to-the-jungle-jobs-scraper` | `rJLnujVhP6ucdnrof` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/getonbrd-jobs-scraper` | `S9jm2Eykh93efOMpg` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/gupy-jobs-scraper` | `nUNyemqHBGy9ZfzAt` | $0.0008 per job, description included, + $0.001 start |
| `data_daemon/onlinejobs-ph-scraper` | `aB8dgZ90P3f9LQtO4` | $0.002 per job + $0.001 start (since 2026-12-07) |
| `data_daemon/nse-corporate-announcements` | `eSClXUsJuOu5RdzmW` | $0.005 per row (since 2026-12-07) |
| `data_daemon/bse-corporate-announcements` | `86mVYH25XQi6IcJn7` | $0.003 per row |
| `data_daemon/india-ipo-tracker` | `Q8tYzzX5YLgPLbQu4` | $0.005 per report row (since 2026-12-07); $0.015 per IPO detail page |
| `data_daemon/tickertape-stocks-scraper` | `LjrpONBpsSkqWrHs5` | $0.002 per index or screener row; $0.02 per full profile (`fullProfile`) |
| `data_daemon/hkex-news-filings` | `qtn4fSQcCZUvhUjW3` | $0.003 per announcement or dealing row; $0.001 per CCASS row |
| `data_daemon/india-company-data` | `z0EYyFoqRpeqe0qMa` | $0.003 per company + $0.001 start; not-found free |
| `data_daemon/india-new-company-registrations` | `Z4okzsYXSCsoUfUXg` | $0.003 per company + $0.001 start |
| `data_daemon/company-domain-finder` | `roygup1whhOGJLYtw` | $0.0006 per company found + $0.001 start; not-found free |
| `data_daemon/importyeti-scraper` | `BtLGgUkBwf8NFc4Cl` | $0.002 per shipment; $0.01 per company profile; + $0.001 start |
| `data_daemon/uk-gazette-insolvency-notices` | `4We8IBpLtJp6OkQd8` | $0.002 per notice + $0.003 per structured record (`includeLinkedData`) |
| `data_daemon/saudi-etimad-tenders` | `exAkYmXl5W8aoBart` | $0.003 per tender + $0.007 per detail page (`includeDetails`) |
| `data_daemon/dubai-property-transactions` | `fSoMCyHMdU0YHp4kk` | $0.002 per transaction (since 2026-11-29) |
| `data_daemon/dubai-rent-contracts` | `sWQ0zNlAEiVGQhnkG` | $0.002 per row (since 2026-12-07) |
| `data_daemon/dubai-real-estate-projects` | `hWi68uNKaalGylgiP` | $0.005 per record |
| `data_daemon/abu-dhabi-property-transactions` | `kekPVFHgEf84zp1O2` | $0.002 per sale (since 2026-11-29) |
| `data_daemon/magicbricks-property-scraper` | `hR1IF1Ih1Z2XgF1Zh` | $0.001 per listing + $0.001 start |
| `data_daemon/zap-imoveis-vivareal-scraper` | `RBeudBKQMko3wcD0p` | $0.001 per listing + $0.001 start |
| `data_daemon/idealista-scraper` | `kVyXvHbeTBOpRYN48` | $0.0005 per listing, or $0.001 with bathrooms, condition and other features (`includeFeatures`), + $0.001 start; the same on every plan |
| `data_daemon/fotocasa-property-scraper` | `GLrUNCWWg3xeWMaU7` | $0.001 per listing, or $0.002 with `includeDetails`, + $0.001 start |
| `data_daemon/immobilienscout24-property-scraper` | `t9lVYi6yaQHMz9anb` | $0.001 per listing, or $0.002 with `includeDetails`, + $0.001 start |
| `data_daemon/bienici-scraper` | `G8yZc0IT1JS7Ogkz3` | $0.0015 per listing, details included, + $0.001 start |
| `data_daemon/otodom-storia-imovirtual-scraper` | `3PKAkHaweKxqYj7bO` | $0.001 per listing, or $0.002 with `includeDetails` (description, coordinates, year built), + $0.001 start |
| `data_daemon/realforeclose-realtaxdeed-auctions` | `bz1o67CgrEVmAS16O` | $0.005 per row; free quote with `estimateOnly` |
| `data_daemon/luma-events-scraper` | `51GnTTp3L9zzrKcb7` | $0.0015 per event, details included, + $0.001 start |
| `data_daemon/podcast-transcript-api` | `UsQxoKWkJ1eolxgIU` | $0.0025 per audio minute (fast model), $0.005 (accurate model), $0.005 per publisher transcript; + $0.001 start |
| `data_daemon/tiktok-profile-scraper` | `8dwkdjAHdWoBHPCTm` | $0.0002 per video, $0.0005 per profile row. In `both` mode both kinds are billed. |
| `data_daemon/instagram-profile-scraper` | `cKf55R5Yak0I0Knm9` | $0.00029 per delivered profile, including the post sample and combined report. |
| `data_daemon/threads-scraper` | `Tora6iB6130dsOau3` | $0.00029 per distinct delivered post. A repeated search can incur charges again. |
| `data_daemon/reels-transcript-api` | `Zpprp0eeERPVFu2gB` | $0.004 per audio minute (fast model), $0.008 (accurate model); + $0.001 start; no-speech, music and failed links free |
| `data_daemon/spyfu-seo-ppc-scraper` | `gX884VVsAaAkEctN7` | $0.003 per domain with data (overview), $0.006 (full report); + $0.001 start; domains without data free |
| `data_daemon/chatgpt-product-feed-generator` | `6cuh8ouL5WfAtpXi1` | $0.001 per product row |
| `data_daemon/elevenlabs-text-to-speech-api` | `e3VGGHkkguYjQnDlT` | $0.002 per 1,000 characters; $0.0005 per voice listed; + $0.001 start; ElevenLabs bills its own credits separately |
| `data_daemon/python-code-runner` | `EokV1Lm140iPjW5Er` | $0.002 per run incl. the first 10 s; $0.002 per further 10 s per GB; + $0.001 start |

Dubai DLD transactions and Abu Dhabi sales have been $0.002 per row since 2026-11-29.

## 2. How to call any of them

Authentication: header `Authorization: Bearer <APIFY_TOKEN>` (token at https://console.apify.com/settings/integrations). In URLs write the actor as `data_daemon~<name>` or use the hex id.

```bash
# synchronous: start, wait (max 300 s), get the records back as JSON (or &format=csv / xlsx; &fields=a,b.c to pick columns)
curl -sS -X POST "https://api.apify.com/v2/acts/data_daemon~iimjobs-jobs-scraper/run-sync-get-dataset-items?clean=1" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"queries":["product manager"],"postedWithinDays":7,"maxJobsPerQuery":50}'

# asynchronous (for runs that may exceed 300 s): start, poll, read
curl -sS -X POST "https://api.apify.com/v2/acts/data_daemon~oracle-hcm-jobs-scraper/runs" -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" -d '{...}'   # -> data.id
curl -sS "https://api.apify.com/v2/actor-runs/{runId}" -H "Authorization: Bearer $APIFY_TOKEN"                                 # -> data.status, data.defaultDatasetId
curl -sS "https://api.apify.com/v2/datasets/{datasetId}/items?clean=1&limit=1000&offset=0" -H "Authorization: Bearer $APIFY_TOKEN"

# live input schema of the deployed build (field names, enums, defaults) - read this before building an input
curl -sS "https://api.apify.com/v2/acts/data_daemon~iimjobs-jobs-scraper/builds/default" -H "Authorization: Bearer $APIFY_TOKEN"   # -> data.inputSchema (JSON string)
```

Other routes: Apify MCP server `https://mcp.apify.com/?tools=data_daemon/iimjobs-jobs-scraper,data_daemon/india-ipo-tracker` (comma-separate any of the names above; Bearer header or OAuth; the tool names are then `data_daemon--<name>`, plus `get-dataset-items` and three other tools for reading runs); two ready addresses with setup and sample questions: [real estate data](mcp/real-estate-data/README.md) (12 Actors) and [India filings and IPO data](mcp/india-filings-ipo-data/README.md) (4 Actors); India Jobs MCP's own server `https://data-daemon--india-jobs-mcp.apify.actor/mcp` (Streamable HTTP, Bearer header); India Company Data's lookup API `GET https://data-daemon--india-company-data.apify.actor/company/<CIN>` or `/search?name=<registered name>` (Bearer header, no run to start); Apify CLI `apify call data_daemon/<name> -i '<json>'`, SDKs `apify-client` for Node.js and Python. The Python examples need version 3 or newer (Python 3.11+): `.call()` returns an object with `run.default_dataset_id`; `run["defaultDatasetId"]` was the form of older versions. Ready scripts: [`examples/run-sync/`](examples/run-sync/), [`examples/only-new-jobs/`](examples/only-new-jobs/).

For a pay-per-event batch in MCP, [set `callOptions.maxTotalChargeUsd` on `call-actor`](mcp/README.md#set-a-dollar-limit-for-one-order) and keep the Actor input’s row limit. The dedicated `data_daemon--india-company-data` tool accepts [one lookup](mcp/README.md#look-up-one-indian-company) and returns a response body. Use a batch for a CIN list or watchlist.

Rules of thumb:
- **Estimate total cost before running.** Include any start units, variable events and optional details in section 1.1. Set the run’s spending cap and use the matching result limit from the live schema. Tell the user the estimate when it is above about $1. For IIMJobs and Hirist with `allJobs`, set `maxJobs` because `maxJobsPerQuery` is ignored.
- **Options that cost more**: `includeLinkedData` on Gazette (+$0.003 per notice, on by default), `includeDetails` on Etimad (+$0.007 per tender), `includeDetails` on ImmoScout24, Otodom/Storia/Imovirtual and Fotocasa ($0.002 instead of $0.001 per listing), `includeFeatures` on Idealista ($0.001 instead of $0.0005), `includeIpoDetails` on the IPO tracker ($0.015 per IPO), `fullProfile` on Tickertape ($0.02 per profile, on by default in `stocks` mode), `output: "profile"` on ImportYeti ($0.01 per profile), `mode: "full"` on SpyFu ($0.006 instead of $0.003 per domain), `model: "accurate"` on podcast transcripts ($0.005 per minute) and on Reels transcripts ($0.008 per minute). On every other actor descriptions and details are included in the row price (on IIMJobs, Hirist and Oracle since 2026-11-02); turning them off only makes runs faster.
- **Daily feeds.** Use one saved history per feed and run each history sequentially. The switch is `onlyNewSinceLastRun` for the job boards except Get on Board, India Jobs Feed, Career Site Jobs API, Oracle, Luma, Gazette, ImportYeti, the property portals, new company registrations and podcast transcripts. Use `onlyNew` on NSE, BSE, HKEX, Etimad, Get on Board, the Dubai and Abu Dhabi registers and Reels transcripts. Use `onlyChanged` in India Company Data watchlist mode.
- **Free quotes.** Dubai transactions, Dubai rents, Abu Dhabi sales, US county auctions, NSE filings and Etimad tenders accept `"estimateOnly": true`. Use the exact field name and a boolean. A typo can start a paid export. Keep the run ID from the asynchronous call. A quote writes a key-value record and no dataset rows.
- **Read a quote.** Once the run succeeds, use `GET /v2/key-value-stores/{defaultKeyValueStoreId}/records/ESTIMATE`. For Abu Dhabi use `ESTIMATE.json`. MCP clients can call `get-key-value-store-record` with `runId` and `recordKey` and read `value`. The [Python and Node commands](README.md#read-a-quote-before-you-order) choose the key automatically. Check coverage, upper bounds and warnings. A missing or partial count is unknown. Review any `readyInput` and the spending cap before a paid run.
- **Avoid paying twice.** Check the live schema for `skipJobIds`, `skipIds` or `skipEventIds`. For jobs, save the board and job ID together. Use overlapping dates and check each result limit. On Instahyre the date is checked per job page, so prefer only-new mode over a one-day filter. If a run stops, recover its dataset and check the status before retrying. The [job clients](examples/only-new-jobs/) demonstrate overlapping dates and spending caps. For property records see section 3.6 before removing any rows.
- **Never fill gaps**: salaries are hidden on most Indian postings (`salaryHidden: true`); report the count of disclosed salaries next to any statistic.
- **Run-sync limit**: 300 s. Full-board exports and big Oracle tenants (JPMC has 7,000+ open jobs) need the async pattern.

## 3. Actor catalog

### 3.1 IIMJobs Jobs Scraper - `data_daemon/iimjobs-jobs-scraper` (`fEBnL9mUQr81TGuh4`)

https://apify.com/data_daemon/iimjobs-jobs-scraper - IIMJobs.com, India's board for MBA, finance, consulting, CA/CFA, sales, HR and senior management roles.

Use when: Indian non-tech hiring data; salary (LPA) where disclosed; applicant counts per posting; company hiring signals with AmbitionBox rating; a daily feed of new management roles.

Input (verified: `{"queries":["product manager"],"postedWithinDays":7,"maxJobsPerQuery":3}` → 3 jobs):

```json
{
  "queries": ["product manager", "investment banking"],
  "locations": ["Bangalore", "Mumbai"],
  "minExperience": 5,
  "maxExperience": 12,
  "postedWithinDays": 7,
  "includeDescription": true,
  "maxJobsPerQuery": 100,
  "maxJobs": 0
}
```

| Field | Notes |
|---|---|
| `queries` string[] | one search per keyword; results de-duplicated across keywords |
| `locations` string[] | city filter matched against the job's listed cities: `Bangalore`, `Mumbai`, `Delhi NCR`, `Gurgaon`, `Pune`, `Hyderabad`, `Chennai`, `Remote`, `Anywhere in India` |
| `minExperience` / `maxExperience` int | years; overlap with the posting's range |
| `postedWithinDays` int | 1–365 calendar days in India. The default is 3 for `allJobs` and for `onlyNewSinceLastRun`. A value of 1 starts at midnight. |
| `includeDescription` bool (default true) | full JD text + HTML and company profile; included in the job price |
| `maxJobsPerQuery` int (default 40), `maxJobs` int (0 = no cap) | cost caps |
| `onlyNewSinceLastRun` bool, `stateName` string, `skipJobIds` array | monitor mode and explicit exclusions; read the live schema |
| `allJobs` bool | Search without keywords. Use a positive `maxJobs` cap. The per-query limit is ignored. |

**IIMJobs import size.** With `allJobs` and an explicit `postedWithinDays`, a large import can reach 500 pages of 20 jobs. At $0.005 per job, 10,000 jobs would cost $50 plus the start charge. Site availability and limits can shorten the result. For a small test, `maxJobs: 50` caps the job cost at $0.25 at list price. Check `RUN-SUMMARY` for an early stop or `unsavedJobIds` before repeating a feed.

Output, one record per job: `id`, `site`, `url`, `title`, `designation`, `company` {`name`, `domain`, `logo`, `confidential`, `ambitionBoxRating`, `ambitionBoxReviews`, `ambitionBoxUrl`, `about`}, `recruiter` {`designation`; `name` only where the board shows it publicly, otherwise masked}, `experienceMinYears`, `experienceMaxYears`, `salaryMinLpa`, `salaryMaxLpa`, `salaryHidden`, `locations` [], `remote`, `skills` [], `mandatorySkills` [], `applicants`, `postedAt` (ISO), `description`, `descriptionHtml` (with `includeDescription`), `query`, `scrapedAt`.

Cost: `job` $0.005 with the description included ($5 per 1,000 jobs) plus one `apify-actor-start` event of $0.001 per run.

### 3.2 Hirist.tech Jobs Scraper - `data_daemon/hirist-jobs-scraper` (`z2fAtS4KgvaqkK85b`)

https://apify.com/data_daemon/hirist-jobs-scraper covers Indian technology jobs. The search fields match IIMJobs in section 3.1. Hirist has a separate paging limit of 201 pages per search. A long date range can exceed it.

Use when: Indian software/data/DevOps/product-tech roles; skills demand (tagged `skills` and `mandatorySkills` per posting); tech salary bands where disclosed; a daily feed of new tech roles.

Input (verified: `{"queries":["python developer"],"postedWithinDays":7,"maxJobsPerQuery":3}` → 3 jobs):

```json
{ "queries": ["data engineer", "python developer"], "locations": ["Bangalore", "Remote"], "postedWithinDays": 1, "includeDescription": false, "maxJobsPerQuery": 200 }
```

Output and cost: as 3.1 (`job` $0.005 with the description, + $0.001 per run).

### 3.3 Oracle HCM / Recruiting Cloud Jobs Scraper - `data_daemon/oracle-hcm-jobs-scraper` (`ADeJJ5VJCcUqYI87X`)

https://apify.com/data_daemon/oracle-hcm-jobs-scraper - every requisition on any Oracle Recruiting Cloud (Oracle Fusion Cloud HCM) career site.

Use when: the user names an employer whose careers page URL contains `oraclecloud.com/hcmUI/CandidateExperience`; counting an employer's open roles by location/category; monitoring a large employer's new postings; building a jobs feed from enterprise career sites. To find a company's site, web-search `site:oraclecloud.com CandidateExperience "<company>"`. Known sites: Oracle `https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/requisitions`, JPMorgan Chase `https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/requisitions`, Marriott `https://ejwl.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/requisitions`, Kotak Mahindra Bank `https://hcbt.fa.em2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/requisitions`, DTCC `https://ebxr.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/requisitions`.

Input (verified: Oracle CX_45001 with `"keyword":"engineer","maxJobsPerSite":3` → 3 jobs):

```json
{
  "careerSiteUrls": ["https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/requisitions"],
  "keyword": "software engineer",
  "location": "India",
  "postedWithinDays": 7,
  "workplaceTypes": ["ORA_REMOTE", "ORA_HYBRID"],
  "includeDetails": true,
  "maxJobsPerSite": 500,
  "maxJobs": 0
}
```

| Field | Notes |
|---|---|
| `careerSiteUrls` string[] (required) | any page of the site works, including a single job URL |
| `keyword` string | omit to list every open requisition |
| `location` string | as typed on the site, e.g. `India`, `London`, `Texas, United States` |
| `postedWithinDays` int | Oracle supports exactly 7 or 30 (other values round up) |
| `workplaceTypes` string[] | `ORA_REMOTE`, `ORA_HYBRID`, `ORA_ON_SITE` |
| `includeDetails` bool (default true) | full description, qualifications, responsibilities, flex fields; included in the job price |
| `maxJobsPerSite` int (default 50; 0 = all), `maxJobs` int | cost caps |
| `onlyNewSinceLastRun` bool, `stateName` string, `skipJobIds` string[] | monitor mode and explicit exclusions |

Output, one record per requisition: `id`, `title`, `url`, `applyUrl`, `tenantHost`, `careerSite` {`origin`, `siteNumber`, `name`}, `postedDate`, `externalPostedStartDate`, `language`, `primaryLocation`, `country`, `locations` [], `remote`, `workplaceType`, `jobFunction`, `category`, `hotJob`, `trending`, `shortDescription`, and with `includeDetails`: `description`, `descriptionHtml`, `qualifications`, `responsibilities`, `corporateDescription`, `skills` [], `flexFields` {employer-defined, e.g. `Role`, `Job Type`}; plus `scrapedAt`. The employer name is `careerSite.name`.

Cost: `job` $0.005 with details included, plus one `apify-actor-start` event of $0.001 per run. Workday, Greenhouse, Lever, Ashby and SmartRecruiters sites: use `data_daemon/career-site-jobs-scraper`.

### 3.4 India IPO Tracker - `data_daemon/india-ipo-tracker` (`Q8tYzzX5YLgPLbQu4`)

[India IPO Tracker](https://apify.com/data_daemon/india-ipo-tracker) reads Chittorgarh and InvestorGain. Use it for upcoming issues, demand by investor group, listing results and event dates.

On 27 December 2026 the 40 live IPOs had no rupee premiums. If the user needs quotes only, use `{"reports":["gmp"],"requireGmp":true,"maxItems":20}`. It can return zero rows at no Actor fee. Preserve the last dated export. Leave the filter off for dates, subscription and other reports.

A hosted default run that day returned 40 IPOs and 31 calendar days, all billable. A hosted quote-only check returned no rows and no billable events. Do not treat a percentage as a rupee amount or a missing amount as zero.

To check dates for up to 20 IPOs at a maximum standard Actor fee of $0.10, use the following input.

```json
{"reports":["currentIpos"],"category":"all","maxItems":20}
```

| Field | Notes |
|---|---|
| `reports` | Choose `currentIpos` for dates, `subscription` for QIB, NII and retail multiples, `calendar` for events or `listingPerformance` for opening and closing prices. The default is `["gmp","calendar"]`. |
| `requireGmp` | Default false. When true, only rows with numeric rupee quotes in `gmp`, `gmpPerformance` or `gmpHistory` qualify. It excludes detail pages and other reports. |
| `category` | `all`, `mainboard` or `sme` |
| `includeIpoDetails` | Default false. Adds one separately billed `ipoDetail` record per IPO where available. |
| `year` | Calendar year for reports covering a year. The live list and calendar ignore it. |
| `ipoNames` | IPO names for `gmpHistory`. History can be empty. |
| `maxItems` | 0 means no limit. |

Read `reportType` first. Issue rows can include `ipoName`, `slug`, `category`, `openDate`, `closeDate`, `listingDate` and `issuePrice`. Subscription fields include `qibX`, `niiX`, `retailX`, `totalX` and `applications`. Join on a shared identifier when available.

Standard fees are $0.005 per `report-row` and $0.015 per `ipo-detail`. See [the report guide](https://datadmon.github.io/guides/india-ipo-gmp-subscription-data-json/) for quote availability and limitations.

### 3.5 Tickertape India Stocks Scraper - `data_daemon/tickertape-stocks-scraper` (`LjrpONBpsSkqWrHs5`)

https://apify.com/data_daemon/tickertape-stocks-scraper - NSE/BSE listed companies via Tickertape: index constituents, a ratio screener, and full fundamentals profiles.

Use when: "list of NIFTY 50 / NIFTY BANK / NIFTY 500 stocks with price and sector", "screen Indian stocks by market cap / PE / dividend yield / ROE", "fundamentals, shareholding history and 10-year financials of RELIANCE".

Input (verified: `{"mode":"index","indexSid":"NIFTY 50","maxItems":5}` → 5 rows; `{"mode":"screener","screenerMatch":{"mrktCapf":{"g":50000}},"maxItems":5}` → 5 rows):

```json
{ "mode": "index", "indexSid": "NIFTY 50" }
{ "mode": "screener", "screenerMatch": { "mrktCapf": { "g": 10000 }, "apef": { "l": 25 }, "divYield": { "g": 1 } }, "screenerSortBy": "mrktCapf", "screenerSortDesc": true, "maxItems": 200 }
{ "mode": "stocks", "stocks": ["RELIANCE", "TCS", "HDFCBANK"], "fullProfile": true }
```

| Field | Notes |
|---|---|
| `mode` | `index`, `screener`, `stocks` |
| `indexSid` | `NIFTY 50`, `NIFTY 100`, `NIFTY 500`, `NIFTY BANK`, `SENSEX`, or Tickertape ids like `.NSEI`, `.NSEBANK` |
| `screenerMatch` object | Tickertape filter: `mrktCapf` (market cap, Cr), `apef` (PE), `pbr` (PB), `divYield`, `roe`, `pr1y` ... with `g` (greater) / `l` (less) |
| `screenerFields` string[] | extra ratio columns on top of the defaults |
| `stocks` string[] | NSE tickers, company names or Tickertape URLs (profile mode) |
| `maxItems` int | 0 = no limit |

Output: index rows `indexSid`, `sid`, `ticker`, `name`, `sector`, `lastPrice`, `change1dPct`, `freeFloatPct`, `url`, `scrapedAt`; screener rows `sid`, `ticker`, `name`, `sector`, `subindustry`, `lastPrice`, `mrktCapf`, `apef`, `pbr`, `divYield`, `roe`, `beta`, `pr1w`, `4wpct`, `url`, `scrapedAt` (+ requested `screenerFields`); stock profiles `ticker`, `name`, `sector`, `industry`, `isin`, `quote`, `marketCapCr`, `pe`, `pb`, `dividendYield`, `roe`, `week52High`, `week52Low`, `scorecard`, `shareholding` (quarterly promoter/FII/DII/MF/retail), `incomeStatementAnnual`, `balanceSheetAnnual`, `cashFlowAnnual`, `incomeStatementQuarterly`, `analystForecast`, `dividends`, `corporateActions`, `mutualFundHoldings`, `peers`, `investmentChecklist`.

Cost: `quote-row` $0.002 (index and screener rows); `stock-profile` $0.02.

### 3.6 Dubai DLD Property Transactions - `data_daemon/dubai-property-transactions` (`fSoMCyHMdU0YHp4kk`)

https://apify.com/data_daemon/dubai-property-transactions - registered transactions from the Dubai Land Department open-data register.

Use when: sold prices and price per sqm by area/project; off-plan vs ready sales volumes; mortgage registrations; weekly market stats for Dubai; comps for a valuation.

**Before exporting.** Rows start on 1 January 2026. The DLD gateway serves the current year only; the Actor also holds a stored copy of 2026. For a sales-only comparison, set `transactionGroup` to `sales`. The default includes mortgages and gifts. First request a quote with `estimateOnly: true` and the same filters. For the export, turn off the quote, cap `maxItems` and set the run’s spending limit. If an older task has the proxy turned off and the gateway refuses the request, restore the managed proxy default. Check the run status before interpreting an empty result.

A Dubai `transactionNumber` can cover several rows. In October 2026, 11,902 sale rows had 11,900 distinct numbers. Keep all rows within a non-overlapping export, including rows with the same number. The [two-market example](examples/uae-property-sales/) maps the fields separately for Dubai and Abu Dhabi and keeps the source row. A source row is meaningful only within its file.

Input (verified: `{"transactionGroup":"sales","maxItems":3}` → 3 rows; dates default to the last 7 days, `daysBack`):

```json
{ "fromDate": "2026-10-01", "toDate": "2026-10-07", "transactionGroup": "sales", "offPlan": "all", "usage": "residential", "propertyType": "unit", "maxItems": 2000 }
```

| Field | Notes |
|---|---|
| `fromDate` / `toDate` `YYYY-MM-DD` | explicit range; otherwise `daysBack` (default 7, up to 365) |
| `transactionGroup` | `all`, `sales`, `mortgages`, `gifts` |
| `offPlan` | `all`, `offplan`, `ready` |
| `freehold` | `all`, `freehold`, `nonfreehold` |
| `usage` | `all`, `residential`, `commercial` |
| `propertyType` | `all`, `unit`, `building`, `land` |
| `areaId` string | leave empty: the register returns 0 rows for any id. Filter the results on their `area` name |
| `includeArabic` bool | adds Arabic names |
| `maxItems` int (default 200; 0 = all in range) | a busy week has 5,000+ sales |
| `onlyNew` bool, `stateName` string | Use the same saved history for sequential incremental runs. Check the last dataset before retrying a stopped run. |
| `sort`, `dateFilter` | `TRANSACTION_NUMBER_ASC` / `TRANSACTION_NUMBER_DESC`; filter on `transactionDate` or `dldBusinessDay` |

Output, one record per transaction: `transactionNumber`, `transactionDate`, `transactionDateTime`, `group`, `groupId`, `procedure` (e.g. `Sell`, `Sell - Pre registration`, `Mortgage Registration`), `procedureId`, `usage`, `offPlan`, `freehold`, `area`, `areaId`, `project`, `masterProject`, `propertyType`, `propertySubType`, `rooms`, `parking`, `buildingAge`, `parcelId`, `propertyId`, `transactionValueAed`, `procedureAreaSqm`, `actualAreaSqm`, `pricePerSqmAed`, `nearestMetro`, `nearestMall`, `nearestLandmark`, `totalSellers`, `totalBuyers`, `source`, `scrapedAt`.

Cost: `transaction` $0.002 ($2 per 1,000) since 2026-11-29.

### 3.7 UK Gazette Insolvency Notices - `data_daemon/uk-gazette-insolvency-notices` (`4We8IBpLtJp6OkQd8`)

https://apify.com/data_daemon/uk-gazette-insolvency-notices - official UK insolvency notices from The Gazette (Open Government Licence).

Use when: lists of companies facing winding-up petitions (incl. HMRC petitions), winding-up orders, administrations, liquidations, creditor meetings; credit-risk and supplier monitoring; insolvency practitioner leads.

Input (verified: `{"noticeTypes":["2450"],"maxItems":3,"includeLinkedData":true}` → 3 rows):

```json
{ "service": "insolvency", "noticeTypes": ["2450", "2452", "2410"], "startPublishDate": "2026-10-01", "text": "", "sortBy": "latest-date", "includeLinkedData": true, "maxItems": 200 }
```

| Field | Notes |
|---|---|
| `service` | `insolvency` (default), `companies`, `all-notices`, `wills-and-probate` |
| `noticeTypes` string[] | Gazette codes: `2450` petitions to wind up, `2451` partnership winding-up petitions, `2452` winding-up orders, `2441` resolutions for winding up, `2432`/`2443` appointment of liquidators, `2410` administration appointments, `2442` meetings of creditors, `2433` notices to creditors; omit for all types in the service |
| `categoryCode` string | e.g. `G205000000` corporate insolvency, `G206000000` personal insolvency |
| `text` string | free text: company name, practitioner, town |
| `startPublishDate` / `endPublishDate` `YYYY-MM-DD` | publication window; or `publishedWithinDays` int |
| `includeLinkedData` bool (default true) | adds the structured record (company number, addresses, court case, practitioners); +$0.003 per notice |
| `maxItems` int (default 40) | cost cap |
| `onlyNewSinceLastRun` bool, `stateName` string | daily feed: each notice delivered once |

Output, one record per notice: `noticeId`, `url`, `title`, `category`, `categories`, `noticeCode`, `noticeTypes`, `published`, `updated`, `publisher`, `status`, `summary`, `contentHtml`, `source`, `scrapedAt`; with `includeLinkedData`: `companyName`, `companyNumber`, `companyTypes`, `registeredOffice`, `principalTradingAddress`, `subjectType`, `dateOfHearing`, `dateOfPetitionPresentation`, `dateToRequestAppearance`, `practitioners` [{`name`, `type`, `firm`, `email`, `telephone`, `address`}], and the full `linkedData` object (petitioner under `linkedData.petitioner`, court and case under `linkedData.hasCourtCase.hasCourt.courtName` / `linkedData.hasCourtCase.caseCode`).

Cost: `notice` $0.002 + `notice-details` $0.003.

### 3.8 Foundit (Monster India) Jobs Scraper - `data_daemon/foundit-jobs-scraper` (`UdAJvB5H72gNbfQfM`)

https://apify.com/data_daemon/foundit-jobs-scraper - foundit.in (formerly Monster India), a general Indian job board across all functions and levels, including many postings syndicated from employers' own career sites.

Use when: Indian jobs outside the MBA and tech niches (sales, BPO, nursing, accounting, operations, freshers); fresher filters by experience band; applicant and view counts; employer vs staffing agency (`company.employerType`); the employer's own apply link for syndicated postings.

Input (verified 2026-10-21: `{"queries":["data analyst"],"locations":["Bangalore"],"postedWithinDays":7,"maxJobsPerQuery":5}` → 5 jobs with descriptions in 8 s):

```json
{
  "queries": ["data analyst", "sales manager"],
  "locations": ["Bangalore", "Mumbai"],
  "minExperience": 0,
  "maxExperience": 3,
  "postedWithinDays": 7,
  "jobTypes": ["Permanent Job"],
  "includeDescription": true,
  "sort": "newest",
  "maxJobsPerQuery": 100,
  "maxJobs": 0
}
```

| Field | Notes |
|---|---|
| `queries` string[] (required) | one search per keyword; a job found by two keywords is saved and charged once |
| `locations` string[] | `Bangalore`, `Mumbai`, `Delhi` (covers Gurugram and Noida), `Hyderabad`, `Chennai`, `Pune`, `Kolkata`, `Ahmedabad`, `Remote`; empty = all of India |
| `minExperience` / `maxExperience` int | years, 0-30; `maxExperience: 1` is a fresher filter; `minExperience` of 1 or more also drops jobs without a stated range |
| `postedWithinDays` int | 1-365 |
| `jobTypes` string[] | `Permanent Job`, `Contract Job`, `Work From Home`, `Internship`, `Temporary` |
| `minSalaryLpa` / `maxSalaryLpa` int | disclosed annual salary in lakh INR; most postings do not disclose pay and are excluded when either is set |
| `includeDescription` bool (default true) | full JD, company profile, skill tags, view count, coordinates; **same price either way**, about twice as fast when off |
| `sort` | `newest` (default) or `relevance` |
| `maxJobsPerQuery` int (default 50), `maxJobs` int (0 = no cap) | cost caps |
| `onlyNewSinceLastRun` bool, `stateName` string, `skipJobIds` string[] | monitor mode (actor-side memory per search in your account, skipped jobs not charged) and explicit exclusions |

Output, one record per job: `id` (number), `dedupKey` (`foundit:<id>`), `url`, `applyUrl` (the employer's site for syndicated jobs), `title`, `company` {`id`, `name` (null when `confidential`), `logo`, `url`, `employerType` (`company` or `consultant`), `about`, `greatPlaceToWork`}, `locations` [], `locationDetails` [{`city`, `state`, `country`, `lat`, `lon`}], `remote`, `experienceMinYears`, `experienceMaxYears`, `salaryMinInr`, `salaryMaxInr`, `salaryMinLpa`, `salaryMaxLpa`, `salaryCurrency`, `salaryHidden`, `jobTypes` [], `employmentTypes` [], `industries` [], `functions` [], `designations` [], `skills` [], `applicants`, `views`, `postedAt`, `createdAt`, `updatedAt`, `closesAt`, `isActive`, `syndicated`, `urgentlyHiring`, `description`, `descriptionHtml`, `query`, `scrapedAt`. Recruiter names and phone numbers are not output.

Cost: `job` $0.0008 with the description included → $0.80 per 1,000 jobs, plus one `apify-actor-start` event of $0.001 per run (FREE-tier list prices).

### 3.9 Luma Events Scraper - `data_daemon/luma-events-scraper` (`51GnTTp3L9zzrKcb7`)

https://apify.com/data_daemon/luma-events-scraper - upcoming public events on Luma (lu.ma / luma.com) from city feeds, categories, keyword search, organiser calendars or event URLs.

Use when: "which AI or tech events are in London this month"; event calendars and newsletters; finding organisers and hosts with their website and social handles; ticket prices, capacity and sold-out status; monitoring an organiser's calendar for new events.

Input (verified 2026-10-21: `{"cities":["London"],"categories":["ai"],"daysAhead":30,"maxEvents":5}` → 5 events with details in 5 s):

```json
{
  "cities": ["London"],
  "categories": ["ai", "tech"],
  "daysAhead": 30,
  "priceType": "any",
  "eventFormat": "any",
  "includeDetails": true,
  "maxEvents": 100,
  "maxEventsPerSource": 0
}
```

| Field | Notes |
|---|---|
| `cities` string[] (required, default `["San Francisco"]`) | Luma discover cities (87), e.g. `San Francisco`, `New York`, `London`, `Berlin`, `Bengaluru`, `Tokyo`, `Singapore`; a `lu.ma/<city>` URL or `discplace-...` id also works; `[]` with `query` searches worldwide |
| `categories` string[] | `ai`, `tech`, `arts`, `climate`, `crypto`, `fitness`, `wellness`, `running`, `books`, `games`, `family`, `fooddrink`; applied around each city |
| `query` string | keyword matched by Luma in names and descriptions (50 best matches per feed) |
| `startUrls` string[] | organiser calendars (`https://lu.ma/planetscale`), single events, city or category pages, or `cal-` / `evt-` / `discplace-` ids; when only URLs are given the default city is not scraped |
| `daysAhead` int, `startDateFrom` / `startDateTo` `YYYY-MM-DD` | date window; feeds are ordered by start date, so `maxEvents` takes the soonest |
| `priceType` | `any`, `free`, `paid` |
| `eventFormat` | `any`, `in-person`, `online` |
| `includeDetails` bool (default true) | description, ticket types, categories, sold-out flag; **same price either way** |
| `maxEvents` int (default 25), `maxEventsPerSource` int (0 = no cap) | cost caps; a city has 50-150 upcoming events |
| `onlyNewSinceLastRun` bool, `stateName` string, `skipEventIds` string[] | monitor mode and explicit exclusions |

Output, one record per event: `id` (`evt-...`), `dedupKey`, `url`, `name`, `startAt`, `endAt` (UTC), `timezone`, `startAtLocal`, `endAtLocal`, `format` (`in-person` or `online`), `venue`, `address`, `city`, `region`, `country`, `countryCode`, `lat`, `lng`, `addressHidden` (venue shown only to registered guests: `venue` and `address` are null and coordinates are rounded to about 1 km), `isFree`, `price`, `maxPrice`, `currency`, `soldOut`, `spotsRemaining`, `nearCapacity`, `requireApproval`, `registration`, `waitlist`, `guestCount`, `eventType`, `seriesId`, `visibility`, `discoverCity`, `calendar` {`id`, `name`, `slug`, `url`, `description`, `avatarUrl`, `website`, `isVerified`, `isPersonal`, `twitter`, `instagram`, `linkedin`, `youtube`, `tiktok`, `city`, `country`}, `hosts` [{`id`, `name`, `bio`, `username`, `profileUrl`, `avatarUrl`, `website`, `linkedin`, `twitter`, `instagram`, `tiktok`, `youtube`, `isVerified`}], `hostNames` [], `categories` [], `coverUrl`, with `includeDetails`: `description`, `descriptionHtml`, `ticketTypes` [{`id`, `name`, `isFree`, `price`, `currency`, `description`, `capacity`, `spotsRemaining`, `requireApproval`, `validFrom`, `validUntil`}]; plus `source` {`type`, `name`} and `scrapedAt`. Guest lists, attendee names, e-mails and phone numbers are never collected.

Cost: `event` $0.0015 with details included → $1.50 per 1,000 events, plus one `apify-actor-start` event of $0.001 per run (FREE-tier list prices).

### 3.10 Instahyre Jobs Scraper - `data_daemon/instahyre-jobs-scraper` (`GMe0nzJEhMj9PV8Mb`)

https://apify.com/data_daemon/instahyre-jobs-scraper - Instahyre, the hiring platform Indian product companies and startups use for engineering, data, product and design roles (about 12,700 open jobs on 2026-10-21; 6,800 in Bangalore, 1,100 work-from-home).

Use when: Indian tech jobs with the hiring company's headcount, founding year, tagline and website; filtering by company size (`small` < 100, `medium` 100-1,000, `large` > 1,000) or by company; work-from-home tech roles; startup hiring signals for B2B sales.

Input (verified 2026-10-21: `{"queries":["python"],"locations":["Bangalore"],"maxJobsPerQuery":5}` → 5 jobs with descriptions in 6 s; the `{}` default returned 50 jobs in 20 s):

```json
{
  "queries": ["python", "golang"],
  "locations": ["Bangalore", "Work From Home"],
  "companySizes": ["small", "medium"],
  "minExperience": 2,
  "maxExperience": 6,
  "postedWithinDays": 30,
  "includeDescription": true,
  "maxJobsPerQuery": 50,
  "maxJobs": 0
}
```

| Field | Notes |
|---|---|
| `queries` string[] (required) | skills or roles, matched against titles and skill tags (broad: `data science` also returns data-engineering roles); `skills` is accepted as an alias |
| `locations` string[] | the site's own names: `Bangalore`, `Mumbai`, `Delhi`, `Gurgaon`, `Noida`, `Hyderabad`, `Chennai`, `Pune`, `Kolkata`, `Ahmedabad`, `Work From Home`, regions (`South India`) and ~300 smaller cities; `Bengaluru`/`Gurugram`/`Remote` are mapped; unknown names are dropped and named in the status message |
| `companySizes` string[] | `small`, `medium`, `large`; applied by the site |
| `companies` string[] | company names; with `queries: []` this lists everything a company posts |
| `jobType` | `all` (default), `full-time`, `internship` |
| `experienceYears` int | the site's own filter: jobs whose range covers this many years; cheapest way to narrow |
| `minExperience` / `maxExperience` int | overlap band, read from each job page; jobs without a stated range are kept |
| `postedWithinDays` int | 1-365; the site has no date filter, so the date is read from each job page and older jobs are left out unpaid |
| `includeDescription` bool (default true) | fetches the job page: description, posting date, experience range, employment type, functions, company website; **same price either way**, about three times as fast when off |
| `maxJobsPerQuery` int (default 50), `maxJobs` int (0 = no cap) | cost caps; the site serves 35 jobs per page |
| `onlyNewSinceLastRun` bool, `stateName` string, `skipJobIds` string[] | monitor mode (actor-side memory per search in your account, skipped jobs not charged) and explicit exclusions |

Output, one record per job: `id` (number), `dedupKey` (`instahyre:<id>`), `url`, `applyUrl` (same page), `title`, `company` {`id`, `name`, `tagline`, `about`, `founded`, `employeeCount`, `size`, `logo`, `website`, `featured`, `diversityEmployer`}, `locations` [], `remote`, `acceptsOutstation`, `experienceMinYears`, `experienceMaxYears`, `employmentType` (`FULL_TIME` / `INTERN`), `skills` [], `functions` [], `postedAt` (day precision), `description`, `descriptionHtml`, `query`, `scrapedAt`. No salary or applicant counts (the site does not publish them); recruiter names are not output.

Cost: `job` $0.0008 with the description included → $0.80 per 1,000 jobs, plus one `apify-actor-start` event of $0.001 per run (FREE-tier list prices).

### 3.11 Welcome to the Jungle Jobs Scraper - `data_daemon/welcome-to-the-jungle-jobs-scraper` (`rJLnujVhP6ucdnrof`)

https://apify.com/data_daemon/welcome-to-the-jungle-jobs-scraper - the France-focused public WTTJ board, including its postings abroad. Does not cover the separate Otta/US/UK personalized matching inventory.

Use when: public WTTJ jobs as JSON, full descriptions and public company profiles; keyword/country/contract/remote filters; a persistent feed of jobs not delivered before.

```json
{"queries":["python"],"countryCodes":["FR"],"contractTypes":["FULL_TIME"],"maxJobs":20}
```

Empty input searches Python and delivers up to 20 jobs. `maxJobsPerQuery` and `maxJobs` default to 20. A source search exposes at most 1,000 accessible hits; narrow broad searches with country/company/contract/language/remote filters. `locations` (office substring) and `postedWithinDays` (unknown dates excluded) are local filters within that source window.

Input: `queries`, `countryCodes`, `locations`, `contractTypes`, `remoteModes` (`fulltime`, `partial`, `punctual`, `no`, `unknown`), `languages`, `companySlugs`, `salaryCurrency`, `postedWithinDays`, `includeDescription` (true), `maxJobsPerQuery`, `maxJobs`, `skipJobIds`, `onlyNewSinceLastRun`, `stateName`.

Only-new memory remembers delivered IDs for 120 days, at most 50,000 per feed. Same named feed shares state across tasks in the account; avoid overlapping runs. Later runs may fill older unseen backlog left by the first run's cap. Output `id`, `sourceId` or `dedupKey` can be used in `skipJobIds`.

Output: stable `id`, `sourceId`, `dedupKey`, `url`, `applyUrl`, `title`, `company`, `locations`, `offices`, `countryCodes`, `remoteMode`, `contractType`, `language`, `salary`, experience/education labels, `profession`, `sectors`, `skills`, `postedAt`, `updatedAt`, `startDate`, full description HTML/text, candidate profile and recruitment process, `query`, `source`, `scrapedAt`. **Salary numbers have inconsistent employer-entered units; preserve them as provided and never guess a multiplier for benchmarking.**

Cost: $0.0008 per delivered job with description included plus $0.001 per run at Free/Starter rates. Skipped/duplicate jobs are not charged. Scale job/start $0.00068/$0.00085; Business+ $0.00056/$0.0007.

### 3.12 Get on Board Jobs Scraper — `data_daemon/getonbrd-jobs-scraper` (`S9jm2Eykh93efOMpg`)

https://apify.com/data_daemon/getonbrd-jobs-scraper — public LATAM tech jobs. `{}` enumerates all 18 categories and returns up to 50 jobs. Results are source ordered within categories, not globally newest first.

Input: `categories` (source slugs), `keywords` (local OR match on title/tags/description), `remoteModalities` (`fully_remote`, `remote_local`, `hybrid`, `no_remote`), `remoteOnly`, `seniorities`, `countries` (source eligibility; names/common ISO codes), `minSalaryUsd` (minimum lower bound, USD/month), `withSalaryOnly`, `postedWithinDays`, `maxItems` (1–10,000, default 50), `onlyNew`, `stateName`, `skipIds`.

Example: `{"categories":["programming"],"remoteOnly":true,"minSalaryUsd":1000,"maxItems":20}`.

Only-new mode retains successfully delivered IDs in named `getonbrd-jobs-state` KVS, scoped by normalized filters plus `stateName`. Cap changes preserve memory; filter changes use separate state. No expiry. Avoid overlapping same-feed runs. Skipped/filtered rows are not charged or marked delivered. Capped runs may leave older unseen backlog.

Output: `id`, `url`, `title`, `company` (id/name/url/website/logo/description/country), `category`, `categoryId`, `tags`, `seniority`, `seniorityCode`, `employmentType`, `modality`, `remote`, `remoteZone`, `countries`, `cities`, `salary` (min/max/currency USD/period month), `description`, `descriptionHtml`, `publishedAt`, `applicationCount`, `source`, `scrapedAt`.

Price: job/start FREE and BRONZE $0.0008/$0.001; SILVER $0.00068/$0.00085; GOLD+ $0.00056/$0.0007. Full description/company included. Repeated IDs skipped without a job charge; an empty repeat still incurs the start fee.

### 3.13 Every other actor: a minimal input

We checked these 40 inputs against the deployed schemas on 1 January 2027. This check did not execute them. See `/builds/default` for current fields and the Store page for output examples. Section 1.1 lists prices.

| Actor | Actor id | Minimal input |
|---|---|---|
| `data_daemon/naukri-jobs-scraper` | `DOYOSKHQvhLynNBd7` | `{"queries":["data analyst"],"maxJobsPerQuery":20}` |
| `data_daemon/shine-jobs-scraper` | `q1hOetk2h2sebleR2` | `{"searchTerms":["python"],"maxJobsPerSearch":20}` |
| `data_daemon/cutshort-jobs-scraper` | `3UpZjg2ohiuXiVqsk` | `{"categories":["Python"],"maxResults":20}` |
| `data_daemon/apna-jobs-scraper` | `B2p841zTWw3MlLWxy` | `{"searchTerms":["telecaller"],"maxJobsPerSearch":20}` |
| `data_daemon/workindia-jobs-scraper` | `xwVW54YeKxvNMEmaW` | `{"cities":["Mumbai"],"maxResults":20}` |
| `data_daemon/unstop-scraper` | `g822pXuHqVz1LRaxK` | `{"opportunityTypes":["jobs","internships"],"maxResultsPerSearch":20}` |
| `data_daemon/india-jobs-feed` | `4i5PwMsrMLQ4GCFxH` | `{"keywords":["data analyst"],"postedWithinDays":7,"maxJobsPerBoard":10}` |
| `data_daemon/india-jobs-mcp` | `0mCza1qIWqj6fu3uj` | `{"tool":"search_jobs","board":"hirist","keywords":"python developer","max":10}` |
| `data_daemon/career-site-jobs-scraper` | `3HfhejYK8brznYLcG` | `{"careerSiteUrls":["https://boards.greenhouse.io/airbnb"],"maxJobsPerSite":20}` |
| `data_daemon/jobgether-jobs-scraper` | `oQDt3G0SuaslWyJec` | `{"keywords":["python"],"maxResults":20}` |
| `data_daemon/gupy-jobs-scraper` | `nUNyemqHBGy9ZfzAt` | `{"searchTerms":["analista de dados"],"maxResultsPerSearch":20}` |
| `data_daemon/onlinejobs-ph-scraper` | `aB8dgZ90P3f9LQtO4` | `{"keywords":["virtual assistant"],"maxResults":20}` |
| `data_daemon/nse-corporate-announcements` | `eSClXUsJuOu5RdzmW` | `{"reports":["announcements"],"daysBack":2,"maxItems":50}` |
| `data_daemon/bse-corporate-announcements` | `86mVYH25XQi6IcJn7` | `{"reports":["announcements"],"daysBack":2,"maxItems":50}` |
| `data_daemon/hkex-news-filings` | `qtn4fSQcCZUvhUjW3` | `{"reports":["announcements"],"daysBack":1,"maxItems":50}` |
| `data_daemon/india-company-data` | `z0EYyFoqRpeqe0qMa` | `{"cins":["L22210MH1995PLC084781"]}` |
| `data_daemon/india-new-company-registrations` | `Z4okzsYXSCsoUfUXg` | `{"recentDates":1,"maxResults":25}` |
| `data_daemon/company-domain-finder` | `roygup1whhOGJLYtw` | `{"companyNames":["Stripe","Siemens"]}` |
| `data_daemon/importyeti-scraper` | `BtLGgUkBwf8NFc4Cl` | `{"companies":["walmart"],"output":"shipments","maxResults":50}` |
| `data_daemon/saudi-etimad-tenders` | `exAkYmXl5W8aoBart` | `{"publishedWithin":"7d","maxItems":50}` |
| `data_daemon/dubai-rent-contracts` | `sWQ0zNlAEiVGQhnkG` | `{"daysBack":7,"usage":"residential","maxItems":100}` |
| `data_daemon/dubai-real-estate-projects` | `hWi68uNKaalGylgiP` | `{"dataset":"projects","status":"active","maxItems":50}` |
| `data_daemon/abu-dhabi-property-transactions` | `kekPVFHgEf84zp1O2` | `{"daysBack":30,"maxItems":100}` |
| `data_daemon/magicbricks-property-scraper` | `hR1IF1Ih1Z2XgF1Zh` | `{"cities":["Mumbai"],"transactionType":"sale","maxResults":20}` |
| `data_daemon/zap-imoveis-vivareal-scraper` | `RBeudBKQMko3wcD0p` | `{"locations":["São Paulo, SP"],"business":"sale","maxResults":20}` |
| `data_daemon/idealista-scraper` | `kVyXvHbeTBOpRYN48` | `{"country":"es","transaction":"sale","locations":["Madrid"],"maxResults":20}` |
| `data_daemon/fotocasa-property-scraper` | `GLrUNCWWg3xeWMaU7` | `{"transaction":"sale","propertyTypes":["apartment"],"locations":["Madrid"],"maxResults":20}` |
| `data_daemon/immobilienscout24-property-scraper` | `t9lVYi6yaQHMz9anb` | `{"transaction":"rent","propertyTypes":["apartment"],"locations":["Berlin"],"maxResults":20}` |
| `data_daemon/bienici-scraper` | `G8yZc0IT1JS7Ogkz3` | `{"transaction":"sale","propertyTypes":["apartment"],"locations":["Lyon"],"maxResults":20}` |
| `data_daemon/otodom-storia-imovirtual-scraper` | `3PKAkHaweKxqYj7bO` | `{"portal":"otodom","transaction":"sale","propertyTypes":["apartment"],"locations":["Warszawa"],"maxResults":20}` |
| `data_daemon/realforeclose-realtaxdeed-auctions` | `bz1o67CgrEVmAS16O` | `{"counties":["Orange FL foreclosure"],"daysBack":0,"daysAhead":7,"status":"upcoming","maxItems":20}` |
| `data_daemon/podcast-transcript-api` | `UsQxoKWkJ1eolxgIU` | `{"podcasts":["https://podcasts.apple.com/us/podcast/up-first-from-npr/id1222114325"],"episodesPerPodcast":1}` |
| `data_daemon/tiktok-profile-scraper` | `8dwkdjAHdWoBHPCTm` | `{"profiles":["nasa"],"maxVideosPerProfile":5,"sortBy":"newest","output":"videos"}` |
| `data_daemon/instagram-profile-scraper` | `cKf55R5Yak0I0Knm9` | `{"profiles":["marvel","marvelstudios"],"maxProfiles":2}` |
| `data_daemon/threads-scraper` | `Tora6iB6130dsOau3` | `{"profiles":["nasa","netflix"],"maxPosts":8}` |
| `data_daemon/reels-transcript-api` | `Zpprp0eeERPVFu2gB` | `{"urls":["https://www.instagram.com/reel/DKuRMDEsbYB/"],"maxItems":10}` |
| `data_daemon/spyfu-seo-ppc-scraper` | `gX884VVsAaAkEctN7` | `{"domains":["shopify.com","hubspot.com","apify.com"],"mode":"overview","countryCode":"US"}` |
| `data_daemon/chatgpt-product-feed-generator` | `6cuh8ouL5WfAtpXi1` | `{"merchantFeedUrls":["https://datadmon.github.io/data/samples/google-merchant-sample-feed.xml"],"maxItems":20}` |
| `data_daemon/elevenlabs-text-to-speech-api` | `e3VGGHkkguYjQnDlT` | `{"voiceSearch":"calm narrator","maxVoices":20}` |
| `data_daemon/python-code-runner` | `EokV1Lm140iPjW5Er` | `{"rows":[{"category":"a","price":2,"qty":3},{"category":"b","price":5,"qty":1}],"sql":"SELECT category, sum(price * qty) AS total FROM rows GROUP BY category"}` |

### 3.14 Compare public social data

Choose the unit before ordering. A follower total is a property of an account. Plays, likes and replies belong to different kinds of posts. Check the [inputs and local comparison example](examples/social-metrics/README.md) before quoting a cost. Confirm the paid action and budget before running. Use public account names and links only.

- **TikTok** returns one row per video in the example. `plays` is a count of plays. `authorFollowers` repeats on a creator's videos, so take one observation per account. For rankings by reach choose `sortBy` = `mostViewed`. A recent-post sample uses `newest`. Use a positive limit.
- **Instagram** returns one row per profile. `postsCount` is a profile total. `latestPosts` holds up to six visible posts. A collaboration can appear on two profiles. Use the combined report for deduplicated totals. A hidden count must stay unknown.
- **Threads** returns one row per distinct post. Use `code` for the join and `observedAt` for the read time. Report the number of posts present in both exports. A post missing from one search might have dropped out of the sample. Carry forward the Actor's NEXT-INPUT when using its comparison modes.

## 4. Not covered (do not route here)

LinkedIn, Indeed, Glassdoor; career-site platforms other than Workday, Greenhouse, Lever, Ashby, SmartRecruiters and Oracle Recruiting Cloud; Indian equity price history, intraday data or F&O; mutual funds; Dubai or Abu Dhabi listings and asking rents; property portals other than Idealista, Fotocasa, ImmoScout24, Bien'ici, Otodom, Storia, Imovirtual, Zap Imóveis, VivaReal and Magicbricks; Companies House filings; other event platforms and any event's attendee list; YouTube transcripts; contact details of people. Only the 52 actors listed in Apify Store under `data_daemon` are public; do not call any other `data_daemon/*` name (for example the Startup India / DPIIT directory actor, which is private).

## 5. Examples in this repository

For Saudi procurement, [compare Etimad awards](examples/etimad-awards/) from local full JSON or JSON Lines exports. The [quote input](examples/etimad-awards/quote.json) uses `{"stage":"awarded","includeDetails":true,"estimateOnly":true}` with a five-tender cap. Check the quoted maximum before any paid export. Reopen an existing order with its run ID. Keep one watchlist for sequential batches. Review conflicting IDs and missing winners before interpreting repeated agency and supplier names.

For NSE announcements and financial results, [the local SQLite example](examples/nse-filings/) checks a downloaded `ESTIMATE` before an order and imports JSON or JSON Lines. Keep the filing ID, reporting period and standalone or consolidated basis. Inspect multiple versions before aggregating. The demo runs without a token or a network request. The separate `nse_history.py` client offers an offline preview and a free count. Only use `buy` with explicit approval for the full order. Use `collect` in the same folder for recovery.

`python/<actor>.py` and `node/<actor>.mjs` (apify-client SDK), `examples/run-sync/` (plain REST, sync and async, stdlib/no-deps), `examples/only-new-jobs/` (scheduled de-duplicated jobs feed), `n8n/` (schedule → HTTP → Google Sheets/Slack workflows), `mcp/` (registry entries and client setup), `skills/daemon-data-apify-actors/SKILL.md` (this catalog as an agent skill). Every Actor also has a documentation page at `https://datadmon.github.io/actors/<name>/`.
