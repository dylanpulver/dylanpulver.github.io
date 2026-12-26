# EU Tenders API (TED)

> Search EU public procurement notices from TED by keyword, buyer country, CPV code and date.

Page: https://dylanpulver.github.io/eu-tenders-api/

## What it does

Search TED by buyer country and CPV prefix to cover related tenders without listing every code. Get the notice title, buyer, CPV codes and official TED link, plus the estimated value and submission deadline when published.

Search public procurement notices published on TED (Tenders Electronic Daily): contract notices, awards and prior information notices from buyers across Europe.

Filter by keywords, buyer country, CPV code or prefix, notice type and publication dates. Each filter must match; within a list, any entry can match. With no filters, it searches the last seven days.

Results include the publication number and date, notice type, procedure type, title, buyer name and country, CPV codes, the official TED link, and the estimated value and submission deadline when the notice gives them. Use the TED link to check whether bidding is open and how to apply.

Each call returns up to 10 rows (set `maxResults` from 1 to 10; the default is 10). Keep the `source` credit when you share results.

## Example

A real call through RapidAPI on 2026-12-26.

Input:

```json
{
  "keywords": [
    "software"
  ],
  "buyerCountries": [
    "DE",
    "FR"
  ],
  "noticeTypes": [
    "contract notice"
  ],
  "maxResults": 2
}
```

Output:

```json
{
  "count": 2,
  "results": [
    {
      "publicationNumber": "884968-2026",
      "publicationDate": "2026-12-21",
      "noticeType": "cn-standard",
      "title": "Germany – Architectural and related services – Erweiterung und Teilsanierung der Soonwaldhalle in Ellern",
      "buyerName": "Verbandsgemeinde Simmern-Rheinböllen",
      "buyerCountry": "DEU",
      "cpvCodes": [
        "71200000",
        "71221000"
      ],
      "procedureType": "neg-w-call",
      "tedUrl": "https://ted.europa.eu/en/notice/-/detail/884968-2026"
    },
    {
      "publicationNumber": "884988-2026",
      "publicationDate": "2026-12-21",
      "noticeType": "cn-standard",
      "title": "Germany – Architectural, construction, engineering and inspection services – Neubau Rathaus Bad Münder - Fachplanung TGA HLS (AG 1-3)",
      "buyerName": "Stadt Bad Münder am Deister",
      "buyerCountry": "DEU",
      "cpvCodes": [
        "71000000",
        "71300000"
      ],
      "estimatedValue": 173718.85,
      "currency": "EUR",
      "procedureType": "neg-w-call",
      "tedUrl": "https://ted.europa.eu/en/notice/-/detail/884988-2026"
    }
  ],
  "source": "TED, Supplement to the Official Journal of the European Union, © European Union (https://ted.europa.eu/en/legal-notice). Fields selected, dates standardised and text filtered."
}
```

Call it:

```sh
curl -X POST 'https://eu-tender-search-ted.p.rapidapi.com/eu-tenders' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: eu-tender-search-ted.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"keywords": ["software"], "buyerCountries": ["DE", "FR"], "noticeTypes": ["contract notice"], "maxResults": 2}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.10 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/eu-tender-search-ted and send it in the X-RapidAPI-Key header.

## Data source

TED, Supplement to the Official Journal of the European Union, © European Union (https://ted.europa.eu/en/legal-notice). Fields selected, dates standardised and text filtered.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/eu-tender-search-ted)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `search_eu_tenders`)](https://dylanpulver.github.io/data-apis-mcp/)
- [Postman collection (public workspace)](https://www.postman.com/dylanryanpulver-959546/data-apis-screenshots-eu-tenders-contractor-licenses-domain-rank-sweden-jobs-wikipedia-pageviews/overview)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
