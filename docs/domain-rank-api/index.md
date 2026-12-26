# Domain Rank API (Majestic Million)

> Bulk Majestic Million lookups: global and TLD rank for up to 10 domains a call.

Page: https://dylanpulver.github.io/domain-rank-api/

## What it does

Check up to 10 domains or URLs per call against the daily Majestic Million. Each match includes current and previous global and TLD ranks, so you can see changes without saving earlier lists. You also get referring subnet and IP counts.

The Majestic Million is a daily list of the million domains with the most referring subnets. Rank 1 is highest. This measures link popularity, not website traffic, Ahrefs DR or Moz DA.

Send domains or http(s) URLs. Each is reduced to its registrable domain (`www.bbc.co.uk` becomes `bbc.co.uk`) and checked once. Each row has `found` and the dataset date. Found domains also have the global and TLD rank, the previous ranks, and referring subnets and IPs. Domains not in the list come back with `found: false` and those fields empty.

Your domains are not visited and not sent to Majestic.

Each call returns up to 10 rows (set `maxResults` from 1 to 10; the default is 10). Keep the `source` credit when you share results.

## Example

A real call through RapidAPI on 2026-12-26.

Input:

```json
{
  "domains": [
    "github.com",
    "https://www.wikipedia.org/",
    "unranked-example.invalid"
  ]
}
```

Output:

```json
{
  "count": 3,
  "results": [
    {
      "domain": "github.com",
      "found": true,
      "globalRank": 10,
      "tldRank": 10,
      "tld": "com",
      "refSubNets": 246480,
      "refIPs": 606550,
      "prevGlobalRank": 10,
      "prevTldRank": 10,
      "datasetDate": "2026-12-26",
      "attribution": "Adapted from the Majestic Million by Majestic (https://majestic.com/reports/majestic-million), CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/)."
    },
    {
      "domain": "wikipedia.org",
      "found": true,
      "globalRank": 11,
      "tldRank": 1,
      "tld": "org",
      "refSubNets": 219870,
      "refIPs": 648969,
      "prevGlobalRank": 11,
      "prevTldRank": 1,
      "datasetDate": "2026-12-26",
      "attribution": "Adapted from the Majestic Million by Majestic (https://majestic.com/reports/majestic-million), CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/)."
    },
    {
      "domain": "unranked-example.invalid",
      "found": false,
      "globalRank": null,
      "tldRank": null,
      "tld": null,
      "refSubNets": null,
      "refIPs": null,
      "prevGlobalRank": null,
      "prevTldRank": null,
      "datasetDate": "2026-12-26",
      "attribution": "Adapted from the Majestic Million by Majestic (https://majestic.com/reports/majestic-million), CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/)."
    }
  ],
  "source": "Adapted from the Majestic Million by Majestic (https://majestic.com/reports/majestic-million) under CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/). Keep this credit when you share results."
}
```

Call it:

```sh
curl -X POST 'https://domain-rank-checker-majestic-million.p.rapidapi.com/domain-rank' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: domain-rank-checker-majestic-million.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"domains": ["github.com", "https://www.wikipedia.org/", "unranked-example.invalid"]}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.02 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/domain-rank-checker-majestic-million and send it in the X-RapidAPI-Key header.

## Data source

Adapted from the Majestic Million by Majestic (https://majestic.com/reports/majestic-million) under CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/). Keep this credit when you share results.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/domain-rank-checker-majestic-million)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `domain_rank`)](https://dylanpulver.github.io/data-apis-mcp/)
- [Postman collection (public workspace)](https://www.postman.com/dylanryanpulver-959546/data-apis-screenshots-eu-tenders-contractor-licenses-domain-rank-sweden-jobs-wikipedia-pageviews/overview)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
