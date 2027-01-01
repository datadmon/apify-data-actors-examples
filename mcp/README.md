# MCP addresses and registry entries

Each folder contains a `server.json` manifest under `io.github.datadmon/*`. Use the remote address directly or check the [official MCP Registry](https://registry.modelcontextprotocol.io/) for the published version. The server is hosted by Apify.

| Kind | Entries | Address |
|---|---|---|
| One Actor | 51 | `https://mcp.apify.com/?tools=data_daemon/<name>` |
| A theme | [Real estate data](real-estate-data/README.md) (12 Actors), [India filings and IPO data](india-filings-ipo-data/README.md) (4 Actors) | the same server with several names after `tools=` |
| Our own server | [India Jobs MCP](india-jobs-mcp/README.md), five tools over ten Indian job boards | `https://data-daemon--india-jobs-mcp.apify.actor/mcp` |

## Connect

The address is in the `server.json`, under `remotes`. Add it to your client as a remote MCP server (Streamable HTTP). Sign in with OAuth, or send `Authorization: Bearer <APIFY_TOKEN>` with a token from [Apify Console](https://console.apify.com/settings/integrations). India Jobs MCP needs the header.

You can put any list of our Actors into one address, separated by commas:

```text
https://mcp.apify.com/?tools=data_daemon/iimjobs-jobs-scraper,data_daemon/hirist-jobs-scraper
```

Most tools named `data_daemon--<name>` start an Actor run. Keep its run ID. The server includes `get-actor-run`, `get-dataset-items`, `get-key-value-store-record` and `abort-actor-run` for these runs. See the [exception for India Company Data](#look-up-one-indian-company) below.

Listing the tools needs a token but costs nothing on `mcp.apify.com`. A 401 without a token is normal. Running an Actor or looking up a company can cost money. Review the input and price before authorizing the call.

## Set a dollar limit for one order

Use this [Apify MCP](https://github.com/apify/apify-mcp-server#readme) address for a batch order with a price ceiling.

```text
https://mcp.apify.com/?tools=call-actor
```

`call-actor` can start **other Actors too**. Keep approval on for each call. Check the exact `actor`, `input` and `callOptions`. On pay-per-event Actors, put the dollar limit in `callOptions.maxTotalChargeUsd`. Putting it inside `input` gives no such protection. The dedicated Dubai sales tool has a row limit and no dollar limit. Keep the row limit as well to bound the work.

**1. Ask for a quote.** Pass this object to `call-actor`. It quotes up to 50 Dubai sales for Monday through Sunday, 2–8 November 2026. Both dates count. Use the exact boolean `estimateOnly` shown here.

```json
{
  "actor": "data_daemon/dubai-property-transactions",
  "input": {
    "transactionGroup": "sales",
    "fromDate": "2026-11-02",
    "toDate": "2026-11-08",
    "maxItems": 50,
    "estimateOnly": true
  },
  "callOptions": {
    "maxTotalChargeUsd": 0.10
  },
  "waitSecs": 30
}
```

Keep the returned run ID. If the call is still running, check it with `get-actor-run`. Replace the placeholder in both calls with the same ID.

```json
{"runId":"QUOTE_RUN_ID"}
```

After success, use `get-key-value-store-record` and read `value`. A quote saves no dataset rows.

```json
{"runId":"QUOTE_RUN_ID","recordKey":"ESTIMATE"}
```

Check the dates, unit price, row cap and warnings. An unknown full count can still have a price ceiling for the sample. Stop if you cannot confirm what the sample will cover or cost.

**2. Optional paid order.** Only after reviewing the quote and approving the purchase, pass the following to `call-actor`. At $0.002 per sale, up to 50 rows cost at most $0.10. This buys a sample. A complete week may contain many more sales.

```json
{
  "actor": "data_daemon/dubai-property-transactions",
  "input": {
    "transactionGroup": "sales",
    "fromDate": "2026-11-02",
    "toDate": "2026-11-08",
    "maxItems": 50,
    "estimateOnly": false
  },
  "callOptions": {
    "maxTotalChargeUsd": 0.10
  },
  "waitSecs": 30
}
```

**3. Retrieve the purchase.** Keep the new run ID. Check status with `get-actor-run`. Use the **paid** run ID with `get-dataset-items` to read 10 rows.

```json
{"runId":"SALE_RUN_ID","limit":10,"fields":"transactionNumber,transactionDate,area,transactionValueAed"}
```

For the next page, use the same run ID and add `"offset": 10`. A page over 262,144 bytes can return a download link. Ask for fewer rows or fields, or [save the existing dataset](../README.md#save-a-large-dataset-or-recover-partial-rows). If the first response gets lost, look up the run in [Console](https://console.apify.com/actors/runs) before starting anything else.

## Look up one Indian company

The dedicated `data_daemon--india-company-data` tool sends one HTTP request. It takes a path and query, unlike a batch input. This example can charge for one company at $0.003 on the Free and Starter plans.

```json
{"method":"GET","path":"/company/L22210MH1995PLC084781","query":{"directors":false}}
```

Check `status`, `bodyOmitted` and `bodyTruncated` before parsing the JSON text in `body`. There is no run ID to poll. For a list of CINs or a watchlist use the [batch input](../python/india-company-data.py) with `call-actor` or the [Store form](https://apify.com/data_daemon/india-company-data). Batch runs have a separate start charge.

Checked on 28 December 2026 against the published tool definitions. The Dubai example also ran offline against our stored November records. These checks placed no live order.

## For the maintainer: publish entries

The files are generated by `scripts/build_examples_repo.py` in the publisher workspace. A published version cannot be changed. Raise the number in `MCP_VERSIONS` there when a text or an address changes.

`python validate_manifests.py` checks every `server.json` here against the registry's JSON schema of 11 December 2025, the current release on 24 December 2026 (`pip install jsonschema`).

From the publisher workspace on Windows:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\mcp-publisher\publish-all.ps1 -ListOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\mcp-publisher\publish-all.ps1
```

The first command lists the entries whose version is not in the registry yet. The second asks for a GitHub device login as `datadmon`, publishes them and reads each one back. The login token of the registry expires within minutes. [`publish-reach.ps1`](publish-reach.ps1) does the same from this folder with a `mcp-publisher` on the PATH.

Check the result: [registry entries of this namespace](https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.datadmon&limit=100&version=latest).
