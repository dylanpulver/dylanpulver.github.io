# Wikipedia Pageviews API (trends and spikes)

> Daily human Wikipedia pageviews for up to 10 articles a call, with 7-day and 30-day change.

Page: https://dylanpulver.github.io/wikipedia-pageviews-api/

## What it does

Get daily Wikipedia views classified as human for up to 10 articles per call. Each match includes the peak day, a spike flag and 7-day and 30-day changes against the preceding periods, saving you the work of comparing daily counts.

Each found article's row has the daily counts, total and daily average, the change over the latest 7 and 30 days against the period before, the peak day and a spike flag. Counts are views Wikimedia classifies as human.

Use exact article titles (`C Sharp (programming language)` for C#) or Wikipedia URLs. Send up to 10 entries, duplicates included; titles, their URLs and redirects to the same article are looked up once. Missing articles come back marked `missing`, with no counts.

Pageviews do not measure search volume, unique readers or purchase intent.

Each call returns up to 10 rows (set `maxResults` from 1 to 10; the default is 10). Keep the `source` credit when you share results.

## Example

A real call through RapidAPI on 2026-12-26.

Input:

```json
{
  "topics": [
    "OpenAI"
  ],
  "days": 7
}
```

Output:

```json
{
  "count": 1,
  "results": [
    {
      "title": "OpenAI",
      "project": "en.wikipedia",
      "url": "https://en.wikipedia.org/wiki/OpenAI",
      "pageId": 48795986,
      "missing": false,
      "totalViews": 50801,
      "dailyAverage": 7257.29,
      "change7dPct": -6.96,
      "change30dPct": -17.32,
      "peakDay": "2026-12-21",
      "peakViews": 8746,
      "spike": false,
      "daily": [
        {
          "date": "2026-12-19",
          "views": 6556
        },
        {
          "date": "2026-12-20",
          "views": 6322
        },
        {
          "date": "2026-12-21",
          "views": 8746
        },
        {
          "date": "2026-12-22",
          "views": 8164
        },
        {
          "date": "2026-12-23",
          "views": 7471
        },
        {
          "date": "2026-12-24",
          "views": 7132
        },
        {
          "date": "2026-12-25",
          "views": 6410
        }
      ]
    }
  ],
  "source": "Pageview counts from the Wikimedia Analytics API, CC0 1.0."
}
```

Call it:

```sh
curl -X POST 'https://wikipedia-pageview-trends.p.rapidapi.com/wiki-interest' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: wikipedia-pageview-trends.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"topics": ["OpenAI"], "days": 7}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.10 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/wikipedia-pageview-trends and send it in the X-RapidAPI-Key header.

## Data source

Pageview counts from the Wikimedia Analytics API, CC0 1.0.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/wikipedia-pageview-trends)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `wikipedia_pageviews`)](https://dylanpulver.github.io/data-apis-mcp/)
- [Postman collection (public workspace)](https://www.postman.com/dylanryanpulver-959546/data-apis-screenshots-eu-tenders-contractor-licenses-domain-rank-sweden-jobs-wikipedia-pageviews/overview)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
