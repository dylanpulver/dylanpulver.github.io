# Website to Markdown (main text, site crawl, changed pages)

> Turn public web pages into clean Markdown, paying only for pages with text.

Page: https://dylanpulver.github.io/website-to-markdown/

## What it does

Turn public web pages into Markdown with metadata and a text fingerprint. Looks for the main section or article and removes common menus, footers and cookie notices. Follows same-site links; with onlyChanged and earlier fingerprints, returns only new or changed pages with text.

Give it websites or individual page addresses. Each result has the page URL, title, description, main text in Markdown, word count and a text fingerprint. Language and modification date come from the page when available.

It keeps headings, lists, tables, links and code. Unusual layouts can leave unwanted text or hide useful sections.

It checks robots.txt and follows links and redirects only within one website. It uses plain HTTP requests and runs no JavaScript: an empty app shell gets a free `needs-javascript` row.

Change checks: set `onlyChanged` to `true` and supply `previousFingerprints` (previous result URLs mapped to fingerprints). Only new or changed pages with text are returned and charged in this mode.

Each site gets 20 page attempts by default, adjustable from 1 to 100. A run stops after 500 page attempts or 300 seconds of crawling.

## Example

A real run on Apify on 2026-12-20. Long text fields are trimmed and marked.

Input:

```json
{
  "startUrls": [
    "https://docs.apify.com/platform/actors"
  ],
  "maxPagesPerSite": 2,
  "maxDepth": 2,
  "onlyChanged": false,
  "maxTotalPages": 500,
  "maxRunSeconds": 300
}
```

Output:

```json
[
  {
    "url": "https://docs.apify.com/actors",
    "title": "Actors | Platform | Apify Documentation",
    "description": "Learn how to develop, run and share serverless cloud programs. Create your own web scraping and automation tools and publish them on the Apify platform.",
    "markdown": "# Actors\n\nCopy for LLM\n\nActors are serverless cloud programs that take a structured JSON input, perform a task (web scraping, browser automation, data processing, and more), and optionally produce a structured output. Run them manually in [Apify Console](https://console.apify.com/actors), through the [API](https://docs.apify.com/api) or [CLI](https://docs.apify.com/cli), or on a [schedule](https://docs.apify.com/actors/running/schedules), and combine them into larger automations.\n\nAdditional context\n\nFor more context, read the [Actor whitepaper](https://whitepaper.actor/).\n\n## Actor lifecycle …(trimmed)",
    "wordCount": 384,
    "language": "en",
    "lastModified": "Sat, 19 Dec 2026 07:53:47 GMT",
    "fingerprint": "013dfa2774ab5abb1b094cfb2b84180dea9ff9e0bfa4a2a256eea32355d5008a",
    "status": "ok"
  }
]
```

Call it:

```sh
curl -X POST 'https://api.apify.com/v2/actors/dylanpulver~website-markdown/run-sync-get-dataset-items' \
  -H 'Authorization: Bearer YOUR_APIFY_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"startUrls": ["https://docs.apify.com/platform/actors"], "maxPagesPerSite": 2, "maxDepth": 2, "onlyChanged": false, "maxTotalPages": 500, "maxRunSeconds": 300}'
```

## Price

US$0.001 per page returned with text, on the Apify Store. Failed and empty pages are free. A run that returns 20 pages with text costs US$0.020.

## Where to get it

- [Run it on the Apify Store](https://apify.com/dylanpulver/website-markdown)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
