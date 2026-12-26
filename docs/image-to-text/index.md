# Image to text (OCR)

> Read printed text in PNG, JPEG, WebP, GIF and PDF files, returned as Markdown.

Page: https://dylanpulver.github.io/image-to-text/

## What it does

Read printed text in PNG, JPEG, WebP, GIF and PDF files. Get Markdown, word counts and warnings in one row per file.

Give it a photo, screenshot, scan or PDF. It reads the printed words and returns Markdown in one row per file it reads. For a GIF, it reads only the first frame.

Each row includes the source, PDF title if available, total pages, pages read, word and table counts, links and Markdown. Check `ok`, `error` and `warnings` first.

The size limit is 50 MiB per file by default (`maxFileMb` up to 200). For PDFs, `maxPagesPerFile` defaults to 200 and can go up to 1000.

What can go wrong: handwriting and tiny text can be misread, and the reader may quietly fix a word misspelled in print. A chart without printed values cannot give you exact numbers. Compare important figures with the original, even when there is no warning.

Images, PDF page images and any selectable text go to OpenAI's API. OpenAI may keep them for up to 30 days to check for abuse. Apify stores the results in your run.

## Example

A real run on Apify on 2026-12-20. Long text fields are trimmed and marked.

Input:

```json
{
  "urls": [
    "https://www.weather.gov/images/safety/heatindexchart-650.jpg"
  ],
  "maxPagesPerFile": 200,
  "pageMarkers": false,
  "maxFileMb": 50
}
```

Output:

```json
[
  {
    "url": "https://www.weather.gov/images/safety/heatindexchart-650.jpg",
    "ok": true,
    "title": null,
    "pages": 1,
    "pagesRead": 1,
    "words": 188,
    "tables": 1,
    "links": [],
    "markdown": "NWS Heat Index\n\nTemperature (°F)\n\n| Relative Humidity (%) | 80 | 82 | 84 | 86 | 88 | 90 | 92 | 94 | 96 | 98 | 100 | 102 | 104 | 106 | 108 | 110 |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n| 40 | 80 | 81 | 83 | 85 | 88 | 91 | 94 | 97 | 101 | 105 | 109 | 114 | 119 | 124 | 130 | 136 |\n| 45 | 80 | 82 | 84 | 87 | 89 | 93 | 96 | 100 | 104 | 109 | 114 | 119 | 124 | 130 | 137 | |\n| 50 | 81 | 83 | 85 | 88 | 91 | 95 | 99 | 103 | 108 | 113 | 118 | 124 | 131 | 137 | | |\n| 55 | 81 | 83 | 86 | 89 | 93 | 97 | 101 | 106 | 112 | 117 | 124 | 130 | 137 | | | |\n| 60 | 82 | 84 | 88 | 91 | 95 | 100 | 105 | 110 | 116 | 123 | 129 | 137 | | | | |\n| 65 | 82 | 85 | 89 | 93 | 98 | 103 | 108 …(trimmed)",
    "warnings": [],
    "error": null
  }
]
```

Call it:

```sh
curl -X POST 'https://api.apify.com/v2/actors/dylanpulver~image-to-text/run-sync-get-dataset-items' \
  -H 'Authorization: Bearer YOUR_APIFY_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"urls": ["https://www.weather.gov/images/safety/heatindexchart-650.jpg"], "maxPagesPerFile": 200, "pageMarkers": false, "maxFileMb": 50}'
```

## Price

US$0.006 per image or PDF page returned with text, on the Apify Store. 100 images with readable text cost US$0.60. There is no file charge. Blank pages and failed files are free. The free Apify plan allows 10 pages and 40 requests per run across all files.

## Where to get it

- [Run it on the Apify Store](https://apify.com/dylanpulver/image-to-text)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
