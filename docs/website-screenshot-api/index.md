# Website Screenshot API (scrolls first)

> Full-page PNG or JPEG screenshots of any public URL, captured after scrolling.

Page: https://dylanpulver.github.io/website-screenshot-api/

## What it does

Send a public URL and get a link to one full-page PNG or JPEG. Capturing a page as soon as it opens can leave images blank. This API scrolls first, waits for images and fonts, and expands scrolling boxes before capture.

Most screenshot APIs capture the page the moment it loads, so pictures that load on scroll come out blank and pages that scroll inside a box come out one screen tall. This one scrolls the whole page first, waits for pictures and fonts, opens out a scrolling box when the page uses one, hides common cookie banners, then captures it top to bottom.

Send a public `url`; everything else is optional. The answer's one result has `imageUrl` (a link to the picture, valid about 7 days), the final address after redirects, the HTTP status, the page title, the picture's width and height, the page's full height and whether it was cut at `maxHeight`. A typical page takes 5 to 25 seconds.

Private and local addresses are refused. Pages behind a login are not supported.

## Example

A real call through RapidAPI on 2026-12-26. Long text fields are trimmed and marked.

Input:

```json
{
  "url": "https://example.com",
  "format": "jpeg",
  "width": 1280
}
```

Output:

```json
{
  "count": 1,
  "results": [
    {
      "url": "https://example.com/",
      "finalUrl": "https://example.com/",
      "statusCode": 200,
      "title": "Example Domain",
      "width": 1280,
      "height": 800,
      "pageHeight": 800,
      "cutAtMaxHeight": false,
      "scrollStoppedBy": "bottom",
      "scrollSteps": 0,
      "innerScrollBox": false,
      "picturesNotLoaded": 0,
      "format": "jpeg",
      "bytes": 57232,
      "tookMs": 2106,
      "phasesMs": {
        "open": 139,
        "settle": 499,
        "hide": 9,
        "scroll": 910,
        "measure": 2,
        "pictures": 1,
        "delay": 501,
        "capture": 44
      },
      "imageUrl": "https://api.apify.com/v2/key-value-stores/…/records/screenshot.jpg?signature=… (link removed: it expires after about 7 days)",
      "linkValidFor": "about 7 days"
    }
  ],
  "source": "Captured live from the page you named. The picture link works for about 7 days."
}
```

Call it:

```sh
curl -X POST 'https://full-page-screenshot-scrolls-first.p.rapidapi.com/screenshot' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: full-page-screenshot-scrolls-first.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"url": "https://example.com", "format": "jpeg", "width": 1280}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.015 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/full-page-screenshot-scrolls-first and send it in the X-RapidAPI-Key header.

## Data source

Captured live from the page you named. The picture link works for about 7 days.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/full-page-screenshot-scrolls-first)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `screenshot_page`)](https://dylanpulver.github.io/data-apis-mcp/)
- [Postman collection (public workspace)](https://www.postman.com/dylanryanpulver-959546/data-apis-screenshots-eu-tenders-contractor-licenses-domain-rank-sweden-jobs-wikipedia-pageviews/overview)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
