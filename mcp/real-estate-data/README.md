# Real estate data over MCP: one address for 12 Actors

This address gives an AI client twelve of our Apify Actors as tools: property listings in nine countries, registered sales and rents in Dubai, registered sales in Abu Dhabi, and county auctions in five US states.

```text
https://mcp.apify.com/?tools=data_daemon/dubai-property-transactions,data_daemon/dubai-rent-contracts,data_daemon/dubai-real-estate-projects,data_daemon/abu-dhabi-property-transactions,data_daemon/idealista-scraper,data_daemon/fotocasa-property-scraper,data_daemon/immobilienscout24-property-scraper,data_daemon/bienici-scraper,data_daemon/otodom-storia-imovirtual-scraper,data_daemon/zap-imoveis-vivareal-scraper,data_daemon/magicbricks-property-scraper,data_daemon/realforeclose-realtaxdeed-auctions
```

The server is Apify's hosted MCP server (Streamable HTTP). The part after `tools=` limits it to these Actors. You need a free Apify account: sign in with OAuth, or send the header `Authorization: Bearer <APIFY_TOKEN>` with a token from [Apify Console](https://console.apify.com/settings/integrations). Without either, the server answers 401. **Every search starts a run in your own Apify account and is charged there.** Listing the tools is free.

## What each tool returns

Tool names are `data_daemon--<name>`. Prices are the list prices of 24 December 2026 on Apify's Free and Starter plans. The last column is what a call costs at most when the agent sets no row limit.

| Where | Tool | Data | Price | Default rows (cost) |
|---|---|---|---|---|
| Dubai | `data_daemon--dubai-property-transactions` | Registered sales, mortgages and gifts from the Dubai Land Department, registrations since 1 January 2026: value in AED, price per m², area, project | $0.002 per row | 200 ($0.40) |
| Dubai | `data_daemon--dubai-rent-contracts` | Registered rent contracts (Ejari), registrations since 1 January 2026: annual rent, size, area, new or renewed | $0.002 per row | 200 ($0.40) |
| Dubai | `data_daemon--dubai-real-estate-projects` | Registered development projects: developer, status, declared value, % completed; or the list of developers | $0.005 per record | 50 ($0.25) |
| Abu Dhabi | `data_daemon--abu-dhabi-property-transactions` | Registered sales since January 2019 (ADREC): price in AED, price per m², district, project, off-plan or ready. | $0.002 per row | 200 ($0.40) |
| Spain, Italy, Portugal | `data_daemon--idealista-scraper` | Idealista listings: price, price cuts, area, rooms, floor, coordinates, agency or owner | $0.0005 per listing, or $0.001 with features; + $0.001 start | 50 ($0.03) |
| Spain | `data_daemon--fotocasa-property-scraper` | Fotocasa listings: price, price cuts, area, bedrooms, coordinates, full description | $0.001 per listing, or $0.002 with details; + $0.001 start | 50 ($0.05) |
| Germany | `data_daemon--immobilienscout24-property-scraper` | ImmoScout24 listings: price or cold rent, area, rooms, address, coordinates; warm rent and energy data with details | $0.001 per listing, or $0.002 with details; + $0.001 start | 50 ($0.05) |
| France | `data_daemon--bienici-scraper` | Bien'ici listings: price, fees, area, rooms, energy class (DPE), description, coordinates | $0.0015 per listing + $0.001 start | 50 ($0.08) |
| Poland, Romania, Portugal | `data_daemon--otodom-storia-imovirtual-scraper` | Otodom, Storia and Imovirtual listings in one schema: price, area, rooms, floor, address, dates | $0.001 per listing, or $0.002 with details; + $0.001 start | 50 ($0.05) |
| Brazil | `data_daemon--zap-imoveis-vivareal-scraper` | Zap Imóveis and VivaReal listings: price, condo fee, IPTU, area, coordinates, agency | $0.001 per listing + $0.001 start | 50 ($0.05) |
| India | `data_daemon--magicbricks-property-scraper` | Magicbricks listings: price, price per sq ft, carpet area, BHK, locality, coordinates | $0.001 per listing + $0.001 start | 50 ($0.05) |
| USA: FL, OH, CO, AZ, NJ | `data_daemon--realforeclose-realtaxdeed-auctions` | County foreclosure, tax deed and sheriff sale auctions from 183 county sites: sale day, case number, address, opening bid, status, sold amount | $0.005 per row | 50 ($0.25) |

Apify adds four tools for reading results: `get-actor-run`, `get-dataset-items`, `get-key-value-store-record` and `abort-actor-run`. An Actor tool returns the status of the run and a dataset id. The agent reads the rows with `get-dataset-items`, 20 at a time unless it asks for more.

**Registered prices and asking prices are different things.** The Dubai and Abu Dhabi registers hold concluded sales and signed contracts. The listing portals hold asking prices. Rows keep the currency and the fields of their source: AED, EUR, PLN, RON, BRL, INR or USD. Magicbricks gives the price per square foot, the others per square metre.

## Take a smaller address if you need one region

The names, descriptions and input fields of all 16 tools are about 108,000 characters, roughly 27,000 tokens at four characters per token (measured 24 December 2026). Some clients put all of that into every conversation. These addresses are smaller:

| Region | Tools | Size | Address |
|---|---|---|---|
| Dubai and Abu Dhabi | 8 | 43,000 characters | `https://mcp.apify.com/?tools=data_daemon/dubai-property-transactions,data_daemon/dubai-rent-contracts,data_daemon/dubai-real-estate-projects,data_daemon/abu-dhabi-property-transactions` |
| Spain, Italy, Portugal | 7 | 34,000 characters | `https://mcp.apify.com/?tools=data_daemon/idealista-scraper,data_daemon/fotocasa-property-scraper,data_daemon/otodom-storia-imovirtual-scraper` |
| Germany, France, Poland, Romania | 7 | 35,000 characters | `https://mcp.apify.com/?tools=data_daemon/immobilienscout24-property-scraper,data_daemon/bienici-scraper,data_daemon/otodom-storia-imovirtual-scraper` |

For one source, use `https://mcp.apify.com/?tools=data_daemon/<name>`. The four helper tools are included in the counts.

## Set it up

**Claude Code.** The single quotes keep the token out of the config file; Claude Code reads `APIFY_TOKEN` from its environment.

```bash
export APIFY_TOKEN=...
claude mcp add --transport http real-estate-data \
  'https://mcp.apify.com/?tools=data_daemon/dubai-property-transactions,data_daemon/dubai-rent-contracts,data_daemon/dubai-real-estate-projects,data_daemon/abu-dhabi-property-transactions,data_daemon/idealista-scraper,data_daemon/fotocasa-property-scraper,data_daemon/immobilienscout24-property-scraper,data_daemon/bienici-scraper,data_daemon/otodom-storia-imovirtual-scraper,data_daemon/zap-imoveis-vivareal-scraper,data_daemon/magicbricks-property-scraper,data_daemon/realforeclose-realtaxdeed-auctions' \
  --header 'Authorization: Bearer ${APIFY_TOKEN}'
claude mcp get real-estate-data      # shows "Connected"
```

**Codex.**

```bash
codex mcp add real-estate-data --bearer-token-env-var APIFY_TOKEN \
  --url 'https://mcp.apify.com/?tools=data_daemon/dubai-property-transactions,data_daemon/dubai-rent-contracts,data_daemon/dubai-real-estate-projects,data_daemon/abu-dhabi-property-transactions,data_daemon/idealista-scraper,data_daemon/fotocasa-property-scraper,data_daemon/immobilienscout24-property-scraper,data_daemon/bienici-scraper,data_daemon/otodom-storia-imovirtual-scraper,data_daemon/zap-imoveis-vivareal-scraper,data_daemon/magicbricks-property-scraper,data_daemon/realforeclose-realtaxdeed-auctions'
```

**Clients with a sign-in window (OAuth).** Paste the address as a remote or custom MCP server and approve access in the browser. No token is needed in the config.

**Clients with a JSON config.** Many read this form. Some use another key for the address, so check your client's documentation.

```json
{
  "mcpServers": {
    "real-estate-data": {
      "url": "https://mcp.apify.com/?tools=data_daemon/dubai-property-transactions,data_daemon/abu-dhabi-property-transactions",
      "headers": { "Authorization": "Bearer <APIFY_TOKEN>" }
    }
  }
}
```

We connected with Claude Code 2.1.357 and listed the tools on 24 December 2026. For Codex 0.179.0 we checked that the command writes the right configuration.

## Questions and the input behind them

The inputs fit the Actors' input schemas of 24 December 2026. We did not run them for this page.

| Question | Tool | Input |
|---|---|---|
| What would a week of off-plan flat sales in Dubai (2–8 November 2026) cost to export? (free quote, no rows) | `data_daemon--dubai-property-transactions` | `{"transactionGroup":"sales","offPlan":"offplan","propertyType":"unit","usage":"residential","fromDate":"2026-11-02","toDate":"2026-11-08","estimateOnly":true}` |
| What rents were registered for new flat leases in Dubai Marina in the last 30 days? | `data_daemon--dubai-rent-contracts` | `{"areas":["Marsa Dubai"],"propertySubTypes":["Flat"],"contractVersion":"new","daysBack":29,"maxItems":200}` |
| What did flats on Al Reem Island sell for in the last 90 days? | `data_daemon--abu-dhabi-property-transactions` | `{"districts":["Al Reem Island"],"propertyTypes":["apartment"],"daysBack":89,"maxItems":200}` |
| Which flats in Berlin came up for rent in the last two days, up to 1,500 euros cold? | `data_daemon--immobilienscout24-property-scraper` | `{"transaction":"rent","propertyTypes":["apartment"],"locations":["Berlin"],"rentType":"cold","maxPrice":1500,"postedWithinDays":2,"maxResults":50}` |
| Which homes in Lisbon are offered by their owners? | `data_daemon--idealista-scraper` | `{"country":"pt","transaction":"sale","locations":["Lisboa"],"advertiser":"private","maxResults":50}` |
| Which foreclosure sales are planned in Orange County, Florida, in the next week? | `data_daemon--realforeclose-realtaxdeed-auctions` | `{"counties":["Orange FL foreclosure"],"daysBack":0,"daysAhead":7,"status":"upcoming","maxItems":50}` |

## Keep the cost in view

- In all three UAE registers, `daysBack` counts dates **before** the end date. For 30 calendar dates including today use `29`. Check source coverage if the range crosses a year boundary.
- Set a positive row limit for a sample. Listing portals use `maxResults`, while registers and auctions use `maxItems`. Check the Actor’s input schema before using zero.
- For a free quote on Dubai sales, Dubai rents, Abu Dhabi sales or US county auctions, use the exact boolean `"estimateOnly": true`. Keep the run ID. A quote has an empty dataset.
- Check `get-actor-run` for success. Then call `get-key-value-store-record` with `runId` and `recordKey`. Read the JSON in `value`. Use `ESTIMATE.json` for Abu Dhabi and `ESTIMATE` for the other three. Check the dates, price and any upper bound. A missing site or incomplete count leaves the total unknown. Check any `readyInput` before placing a paid order. [Read a quote without MCP](../../README.md#read-a-quote-before-you-order).
- The listing portals have `onlyNewSinceLastRun`. Dubai and Abu Dhabi registers have `onlyNew`. Keep the same saved history and let one run finish before the next begins. History limits, changes and interrupted writes can let an old row through again. Check the previous dataset before retrying. A start fee can apply even when there are no new listings.
- For a pay-per-event batch order, [set a dollar limit with `call-actor`](../README.md#set-a-dollar-limit-for-one-order). Apify Console also has a monthly limit under Billing > Limits.

## Not in here

Phone numbers and e-mail addresses of owners or agents, buyer and seller names, other countries, and a merged table across sources. For Dubai and Abu Dhabi sales in one table see the [UAE example](../../examples/uae-property-sales/).

The same Actors work without MCP: each has a [Python, Node.js and n8n example](../../README.md#actors) and a [documentation page](https://datadmon.github.io/). Registry entry: [`server.json`](server.json).

We publish these Actors as [Daemon Data](https://apify.com/data_daemon) and earn money when you run them. Not affiliated with the Dubai Land Department, ADREC, the county courts or any of the property portals named here.
