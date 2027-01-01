# Compare TikTok, Instagram or Threads exports in a spreadsheet

Which posts moved, and which just fell out of your sample? [compare.py](compare.py) pairs public posts or profiles by ID. It prints a summary and can write a CSV with the changes behind each number. It runs on your machine using Python 3.10 or newer. The comparison needs no credentials or packages.

## Try the two TikTok snapshots

From the repository root, run the following commands. Use a new filename each time you create a CSV.

```bash
cd examples/social-metrics
python compare.py samples/tiktok-earlier.json samples/tiktok-later.json --csv video-changes.csv
python compare.py samples/instagram-earlier.json samples/instagram-later.json
python compare.py samples/threads-earlier.json samples/threads-later.json
```

Open `video-changes.csv` in a spreadsheet. Filter `metric` to `comments`, then sort `delta` from smallest to largest. Eleven videos had fewer reported comments, two had more and seven held steady. A drop can be real in the exported numbers. These two readings cannot tell us the cause.

### What the samples show

We publish the three paid Actors used for these checks. The [sample files](samples/) come from six of our own reads of public pages on December 29, 2026. We replaced the IDs with local numbers, kept the UTC observation times and counters, and removed handles, URLs and post text.

| Public sample | First read UTC | Second read UTC | Matched IDs | Change in reported counts |
|---|---|---|---|---|
| TikTok videos | 12:09 | 12:22 | 20 | Plays +2,000, comments −19, shares +17, saves +33 |
| Instagram profiles | 12:26 | 12:33 | 36 | Follower and post totals unchanged |
| Threads posts | 13:02 | 13:07 | 8 | Likes +19, replies +2 |

These are closely spaced observations. A platform may round or delay counts. A sum of follower counts can include a person more than once. No result measures the number of unique viewers.

## Use your own exports

1. Export two complete datasets from the same platform as JSON arrays, JSON Lines (`.jsonl` or `.ndjson`) or UTF-8 CSV. Keep a separate file for each observation. JSON keeps long IDs intact. Spreadsheet software can silently round them.
2. Run `python compare.py first.json second.json --csv changes.csv` from this directory. The earlier observation goes first. Use the time each counter was read.
3. Look at `matched`, `earlierOnly` and `laterOnly` before interpreting totals. A post missing from a search may have moved down the results. A new row in an export may be an older post.
4. For each metric, the totals use only IDs with both counts available. `missing` counts matched IDs with an unavailable observation. A blank delta means no comparison. A zero means both counts were visible and equal.

| Row | Key | Observation time | Compared fields |
|---|---|---|---|
| TikTok video | `id` | `scrapedAt` | plays, likes, comments, shares, saves |
| TikTok profile | `profileId` | `scrapedAt` | followers, total likes, video count |
| Instagram profile | `id` | `scrapedAt` | followers, post count |
| Threads post | `code` | `observedAt` | visible likes, direct replies, reposts, quotes |

The tool keeps both TikTok row types separate. It counts a repeated observation once and stops on conflicting observations of the same ID within one file. If you have a Threads changes-only export, unchanged posts can be absent by design. Use two full captures to measure every matched post.

## Getting a first dataset

Already have two exports? The comparison above is free to use. To collect fresh data, choose one of the following paid services. Review the input and total spend before ordering. The [profile list tool](https://datadmon.github.io/tools/social-profile-list/) can turn pasted public profile links into separate inputs locally.

| Service and guide | Preview locally | What you pay for |
|---|---|---|
| [TikTok Profile Scraper](https://datadmon.github.io/actors/tiktok-profile-scraper/) | [Python](../../python/tiktok-profile-scraper.py) · [Node](../../node/tiktok-profile-scraper.mjs) | $0.20 per 1,000 videos or $0.50 per 1,000 profile rows. Both are charged in mixed output. |
| [Instagram Profile Scraper](https://datadmon.github.io/actors/instagram-profile-scraper/) | [Python](../../python/instagram-profile-scraper.py) · [Node](../../node/instagram-profile-scraper.mjs) | $0.29 per 1,000 delivered profiles. Each includes up to six visible posts. |
| [Threads Scraper](https://datadmon.github.io/actors/threads-scraper/) | [Python](../../python/threads-scraper.py) · [Node](../../node/threads-scraper.mjs) | $0.29 per 1,000 distinct posts delivered. |

Running a linked Python or Node file with no arguments prints the input locally. `--buy USD_LIMIT` places a paid order. To compare the same TikTok videos, keep the profile list, sort order and date range fixed. For Threads, you can use [specific post links](https://datadmon.github.io/actors/threads-scraper/#track-posts) for a fixed list. For Instagram, joining the profile IDs avoids adding together the same creator's follower total repeatedly.

## Google Sheets

The three n8n templates below start with a [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/). Each one sends a small sample input to Apify and appends the returned rows. A manual execution is a paid run with a [$0.01 maximum charge](https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post). A second click places another order. If the connection times out, check Apify Console for an existing run before trying again.

Use one tab per platform. Paste the matching tab-separated header into cell A1. Set the ID and code columns to plain text before the first import. Keep the original JSON for comparisons if your spreadsheet converts long IDs to numbers.

[TikTok Profile Scraper template](../../n8n/tiktok-profile-scraper.json)

```text
type	id	username	url	publishedAt	scrapedAt	plays	likes	comments	shares	saves	authorFollowers
```

[Instagram Profile Scraper template](../../n8n/instagram-profile-scraper.json)

```text
id	username	url	followersCount	postsCount	samplePostCount	measuredPostCount	medianInteractions	collaborationPostCount	scrapedAt
```

[Threads Scraper template](../../n8n/threads-scraper.json)

```text
code	username	url	postedAt	observedAt	likesHidden	likes	replies	reposts	quotes	change
```

Import the JSON file into n8n. Point the Google Sheets node to your spreadsheet and tab, connect your Google account, and use a Header Auth credential for the HTTP node. The header name is `Authorization` and the value is `Bearer` followed by a space and your Apify token. Keep credentials in n8n. Review inputs, output columns and cost before running. We checked the templates and request fields offline. No paid workflow ran as part of this example.
