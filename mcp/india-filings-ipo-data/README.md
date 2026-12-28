# India filings and IPO data over MCP: one address for 4 Actors

This address gives an AI client four Apify Actors for National Stock Exchange (NSE) and BSE filings, Indian IPO dates and subscription, and stock fundamentals.

```text
https://mcp.apify.com/?tools=data_daemon/nse-corporate-announcements,data_daemon/bse-corporate-announcements,data_daemon/india-ipo-tracker,data_daemon/tickertape-stocks-scraper
```

The server is Apify's hosted MCP server (Streamable HTTP). The part after `tools=` limits it to these Actors. You need a free Apify account: sign in with OAuth, or send the header `Authorization: Bearer <APIFY_TOKEN>` with a token from [Apify Console](https://console.apify.com/settings/integrations). Without either, the server answers 401. **Every search starts a run in your own Apify account and is charged there.** Listing the tools is free.

## What each tool returns

Prices are the list prices of 24 December 2026 on Apify's Free and Starter plans. The last column is what a call returns when the agent sets no row limit.

| Tool | Data | Price | Default rows (cost) |
|---|---|---|---|
| `data_daemon--nse-corporate-announcements` | NSE filings: announcements with summary and PDF link, corporate actions, board meetings, bulk and block deals, quarterly results as numbers, insider trades, shareholding, credit ratings, IPO offer documents | $0.005 per row | 50 per report ($0.25) |
| `data_daemon--bse-corporate-announcements` | BSE filings: announcements with summary and PDF link, corporate actions, board meetings, results calendar, bulk and block deals | $0.003 per row | 50 per report ($0.15) |
| `data_daemon--india-ipo-tracker` | Mainboard and SME IPOs, QIB, NII and retail subscription, calendar and listing gains | $0.005 per row and $0.015 per IPO detail page | No default limit. Start with 20 report rows for up to $0.10. |
| `data_daemon--tickertape-stocks-scraper` | NSE and BSE stocks from Tickertape: index members, a ratio screener, full profiles with 10 years of financials | $0.002 per index or screener row; $0.02 per full profile | **No limit.** A full profile per company named |

Apify adds four tools for reading results: `get-actor-run`, `get-dataset-items`, `get-key-value-store-record` and `abort-actor-run`. An Actor tool returns the status of the run and a dataset id. The agent reads the rows with `get-dataset-items`, 20 at a time unless it asks for more.

All eight tools together are about 39,000 characters of names, descriptions and input fields, roughly 10,000 tokens at four characters per token (measured 24 December 2026).

**Rupee premiums.** On 27 December 2026 the 40 live IPOs had no rupee premiums. If the user needs quotes only, use `{"reports":["gmp"],"requireGmp":true,"maxItems":20}`. It can return zero rows at no Actor fee. Preserve the last dated export. Leave the filter off for dates, subscription and other reports.

A grey market premium is unofficial. Filings are read when a run starts. These tools provide neither a live push stream nor intraday trading prices.

## Set it up

**Claude Code.** The single quotes keep the token out of the config file; Claude Code reads `APIFY_TOKEN` from its environment.

```bash
export APIFY_TOKEN=...
claude mcp add --transport http india-filings \
  'https://mcp.apify.com/?tools=data_daemon/nse-corporate-announcements,data_daemon/bse-corporate-announcements,data_daemon/india-ipo-tracker,data_daemon/tickertape-stocks-scraper' \
  --header 'Authorization: Bearer ${APIFY_TOKEN}'
claude mcp get india-filings      # shows "Connected"
```

**Codex.**

```bash
codex mcp add india-filings --bearer-token-env-var APIFY_TOKEN \
  --url 'https://mcp.apify.com/?tools=data_daemon/nse-corporate-announcements,data_daemon/bse-corporate-announcements,data_daemon/india-ipo-tracker,data_daemon/tickertape-stocks-scraper'
```

**Clients with a sign-in window (OAuth).** Paste the address as a remote or custom MCP server and approve access in the browser. No token is needed in the config.

**Clients with a JSON config.** Many read this form. Some use another key for the address, so check your client's documentation.

```json
{
  "mcpServers": {
    "india-filings": {
      "url": "https://mcp.apify.com/?tools=data_daemon/nse-corporate-announcements,data_daemon/bse-corporate-announcements,data_daemon/india-ipo-tracker,data_daemon/tickertape-stocks-scraper",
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
| When are the next board meetings of Reliance, TCS and Infosys? | `data_daemon--nse-corporate-announcements` | `{"reports":["boardMeetings"],"symbols":["RELIANCE","TCS","INFY"],"daysAhead":30,"maxItems":20}` |
| Which insider trades were filed on NSE this week? | `data_daemon--nse-corporate-announcements` | `{"reports":["insiderTrading"],"daysBack":7,"maxItems":100}` |
| What did HDFC Bank announce on BSE in the last two days? | `data_daemon--bse-corporate-announcements` | `{"reports":["announcements"],"symbols":["HDFCBANK"],"daysBack":2,"maxItems":20}` |
| Which IPOs are open or upcoming? | `data_daemon--india-ipo-tracker` | `{"reports":["currentIpos"],"maxItems":20}` |
| How far are issues subscribed by investor group? | `data_daemon--india-ipo-tracker` | `{"reports":["subscription"],"maxItems":20}` |
| Which NIFTY 50 companies are in which sector? | `data_daemon--tickertape-stocks-scraper` | `{"mode":"index","indexSid":"NIFTY 50","maxItems":50}` |
| What do the last ten annual income statements of TCS show? | `data_daemon--tickertape-stocks-scraper` | `{"mode":"stocks","stocks":["TCS"],"fullProfile":true,"maxItems":1}` |

## Keep the cost in view

- Tell the agent how many rows you want. The field is `maxItems` in all four tools. On NSE and BSE it counts per report; `0` means no limit.
- For a free NSE quote set the boolean `"estimateOnly": true` and keep the run ID. A quote writes no dataset rows. Once `get-actor-run` shows success, call `get-key-value-store-record` with that `runId` and `recordKey` set to `ESTIMATE`. Read `value`. Check individual reports, errors, the row cap and price. Counts can be approximate. A missing count leaves the total unknown. [Read a quote without MCP](../../README.md#read-a-quote-before-you-order).
- NSE and BSE have `onlyNew`. Keep the same saved history and let one run finish before the next begins. Changed filings and older records outside the saved history can appear again. Check the previous dataset before retrying.
- For a pay-per-event batch order, [set a dollar limit with `call-actor`](../README.md#set-a-dollar-limit-for-one-order). Apify Console also has a monthly limit under Billing > Limits.

The same Actors work without MCP: each has a [Python, Node.js and n8n example](../../README.md#actors) and a [documentation page](https://datadmon.github.io/). Indian company records by CIN and newly registered companies are separate Actors, [`india-company-data`](https://apify.com/data_daemon/india-company-data) and [`india-new-company-registrations`](https://apify.com/data_daemon/india-new-company-registrations). Registry entry: [`server.json`](server.json).

We publish these Actors as [Daemon Data](https://apify.com/data_daemon) and earn money when you run them. Not affiliated with NSE, BSE or Tickertape.
