# Sweden Jobs API (Platsbanken)

> Live Swedish job ads from Platsbanken, the Swedish Public Employment Service's job board.

Page: https://dylanpulver.github.io/sweden-jobs-api/

## What it does

Get live Platsbanken ads with the employer, occupation, location, application deadline and official ad link. Filter by remote work or municipality. Search for Malmo to find Malmö jobs without having to enter the ö.

Each row has the ad headline, employer, occupation and occupation group, municipality and region, employment type, working hours, salary type, publication date, application deadline and the official Platsbanken link to read the ad or apply.

Names ignore case and accept a for å or ä and o for ö (Malmo, Goteborg). Ads whose headlines fail a privacy check are skipped, so results can be fewer than on Platsbanken.

Each call returns up to 10 rows (set `maxResults` from 1 to 10; the default is 10). Keep the `source` credit when you share results.

## Example

A real call through RapidAPI on 2026-12-26.

Input:

```json
{
  "keywords": "developer",
  "maxResults": 2
}
```

Output:

```json
{
  "count": 2,
  "results": [
    {
      "id": "31900091",
      "employerName": "NDP IT AB",
      "occupation": "Mjukvaruutvecklare",
      "occupationGroup": "Mjukvaru- och systemutvecklare m.fl.",
      "municipality": "Stockholm",
      "region": "Stockholms län",
      "employmentType": "Vanlig anställning",
      "workingHours": "Heltid",
      "remote": false,
      "publishedAt": "2026-12-24T19:28:01",
      "applicationDeadline": "2027-01-23T23:59:59",
      "link": "https://arbetsformedlingen.se/platsbanken/annonser/31900091",
      "salaryType": "Fast månads- vecko- eller timlön",
      "headline": "Fullstack mjukvaruutvecklare"
    },
    {
      "id": "31898967",
      "employerName": "Iver Accelerate AB",
      "occupation": "Systemutvecklare/Programmerare",
      "occupationGroup": "Mjukvaru- och systemutvecklare m.fl.",
      "municipality": "Västerås",
      "region": "Västmanlands län",
      "employmentType": "Vanlig anställning",
      "workingHours": "Heltid",
      "publishedAt": "2026-12-23T15:42:02",
      "applicationDeadline": "2027-06-21T23:59:59",
      "link": "https://arbetsformedlingen.se/platsbanken/annonser/31898967",
      "salaryType": "Fast månads- vecko- eller timlön",
      "headline": "Senior AI Engineer"
    }
  ],
  "source": "Arbetsförmedlingen, Platsbanken via JobSearch, CC0 1.0."
}
```

Call it:

```sh
curl -X POST 'https://sweden-job-ads-platsbanken.p.rapidapi.com/sweden-jobs' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: sweden-job-ads-platsbanken.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"keywords": "developer", "maxResults": 2}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.02 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/sweden-job-ads-platsbanken and send it in the X-RapidAPI-Key header.

## Data source

Arbetsförmedlingen, Platsbanken via JobSearch, CC0 1.0.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/sweden-job-ads-platsbanken)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `search_sweden_jobs`)](https://dylanpulver.github.io/data-apis-mcp/)
- [Postman collection (public workspace)](https://www.postman.com/dylanryanpulver-959546/data-apis-screenshots-eu-tenders-contractor-licenses-domain-rank-sweden-jobs-wikipedia-pageviews/overview)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
