# PDF to Markdown Converter (scans, tables, page markers)

> Convert PDFs and scans to Markdown, with data tables written as Markdown and optional page markers.

Page: https://dylanpulver.github.io/pdf-to-markdown/

## What it does

Convert PDFs and scans from public links or store keys to Markdown, with data tables written as Markdown and optional page markers. Where a page has selectable text, the tool compares its numbers and signs with the Markdown, reads the page again if they differ, and warns if much still differs.

It can read scans, put columns in reading order, write data tables as Markdown and transcribe formulas as LaTeX. You can also submit PNG, JPEG, WebP and GIF files; each image counts as a file with one page.

Use `urls` for public HTTP or HTTPS links, or `files` for store keys and public upload URLs. The defaults are 50 MiB per file (`maxFileMb`) and the first 200 pages (`maxPagesPerFile`); the maximum settings are 200 MiB and 1000 pages.

Each processed file gets a dataset row. Check `ok`, `error` and `warnings` first. The row includes the supplied URL or key, title if available, total pages, pages read, word and table counts, link destinations and Markdown.

What to check: poor scans and dense formulas can be misread. Charts without printed values cannot supply exact numbers. A single wrong number on a page full of numbers can pass without a warning. Check figures that matter against the PDF. Files that need a password cannot be read.

Images and text are sent to OpenAI's API to be read. OpenAI may keep what it receives for up to 30 days to check for abuse. The text is stored only in your run's results.

## Example

A real run on Apify on 2026-12-21. Long text fields are trimmed and marked.

Input:

```json
{
  "urls": [
    "https://www.federalreserve.gov/releases/h41/20251211/h41.pdf"
  ],
  "maxPagesPerFile": 3,
  "pageMarkers": true,
  "maxFileMb": 50
}
```

Output:

```json
[
  {
    "url": "https://www.federalreserve.gov/releases/h41/20251211/h41.pdf",
    "ok": true,
    "title": null,
    "pages": 11,
    "pagesRead": 3,
    "words": 1304,
    "tables": 3,
    "links": [],
    "markdown": "<!-- Page 1 -->\n\n# FEDERAL RESERVE statistical release\n\nH.4.1\n\n## Factors Affecting Reserve Balances of Depository Institutions and Condition Statement of Federal Reserve Banks\n\nDecember 11, 2025\n\n### 1. Factors Affecting Reserve Balances of Depository Institutions\n\nMillions of dollars\n\n| Reserve Bank credit, related items, and reserve balances of depository institutions at Federal Reserve Banks | Averages of daily figures — Week ended Dec 10, 2025 | Averages of daily figures — Change from week ended Dec 3, 2025 | Averages of daily figures — Change from week ended Dec 11, 2024 | Wednesday Dec …(trimmed)",
    "warnings": [
      "Page 1: some numbers may be missing or wrong.",
      "Page 2: some numbers may be missing or wrong.",
      "Stopped at maxPagesPerFile."
    ],
    "error": null
  }
]
```

Call it:

```sh
curl -X POST 'https://api.apify.com/v2/actors/dylanpulver~pdf-to-markdown/run-sync-get-dataset-items' \
  -H 'Authorization: Bearer YOUR_APIFY_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"urls": ["https://www.federalreserve.gov/releases/h41/20251211/h41.pdf"], "maxPagesPerFile": 3, "pageMarkers": true, "maxFileMb": 50}'
```

## Price

US$0.005 per converted file plus US$0.006 per page read and returned, on the Apify Store. Failed files and blank pages are free. One 20-page PDF costs US$0.125 if all pages are returned. The free Apify plan allows 10 pages per run across all files.

## Where to get it

- [Run it on the Apify Store](https://apify.com/dylanpulver/pdf-to-markdown)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
