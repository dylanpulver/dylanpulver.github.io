# Contractor License Lookup API (Oregon, Washington, Texas)

> Search contractor license records from three state agencies, refreshed daily.

Page: https://dylanpulver.github.io/contractor-license-api/

## What it does

Search three states' license records in one place with daily updates. Get license type, business name, expiration date and a source link. Oregon also includes bond and insurance details. Texas records lack status, so set "status" to "all" to include them.

Search public contractor license records from three state agencies, refreshed daily: Oregon Construction Contractors Board, Washington Labor & Industries and Texas TDLR.

Look up a license number, or search by business name, license type, city, county, ZIP code, status and expiration window. Results include license type and class, status, issue and expiration dates, business name, city, county and ZIP, the source name and link (Washington rows link to the official license lookup), and for Oregon, bond and insurance companies and expiration dates.

What it does not include: street addresses, phone numbers, email addresses or separate owner names. A public business name can be a person's name.

Texas records carry an expiration date but no status, so they show `unknown` and the default `active` filter leaves them out: use `"status": "all"` (every status) or `"unknown"` (only records without one) for Texas. A future expiration date alone does not confirm a license is active. Washington excludes individual registrations.

Each call returns up to 10 rows (set `maxResults` from 1 to 10; the default is 10). Keep the `source` credit when you share results.

## Example

A real call through RapidAPI on 2026-12-26.

Input:

```json
{
  "states": [
    "OR"
  ],
  "licenseTypes": [
    "RGC"
  ],
  "city": "Portland",
  "maxResults": 2
}
```

Output:

```json
{
  "count": 2,
  "results": [
    {
      "state": "OR",
      "licenseNumber": "100310",
      "licenseType": "RGC",
      "licenseClass": "Residential General Contractor",
      "status": "active",
      "issueDate": "1994-06-22",
      "expirationDate": "2028-07-30",
      "businessName": "HABITAT FOR HUMANITY PORTLAND METRO EAST",
      "city": "PORTLAND",
      "county": "Multnomah",
      "zip": "97211",
      "bondCompany": "TRAVELERS CASUALTY & SURETY CO OF AMERICA",
      "bondExpirationDate": "2028-07-30",
      "insuranceCompany": "ACE AMERICAN INSURANCE CO",
      "insuranceExpirationDate": "2027-04-01",
      "sourceName": "Oregon CCB Active Licenses",
      "sourceUrl": "https://data.oregon.gov/business/CCB-Active-Licenses/g77e-6bhs",
      "retrievedAt": "2026-12-26T08:00:31.144Z"
    },
    {
      "state": "OR",
      "licenseNumber": "100379",
      "licenseType": "RGC",
      "licenseClass": "Residential General Contractor",
      "status": "active",
      "issueDate": "1994-06-23",
      "expirationDate": "2027-08-22",
      "businessName": "R & B HOMES INC",
      "city": "PORTLAND",
      "county": "Multnomah",
      "zip": "97219",
      "bondCompany": "WESTERN SURETY COMPANY",
      "bondExpirationDate": "2027-08-22",
      "insuranceCompany": "US SPECIALTY INSURANCE COMPANY",
      "insuranceExpirationDate": "2027-06-19",
      "sourceName": "Oregon CCB Active Licenses",
      "sourceUrl": "https://data.oregon.gov/business/CCB-Active-Licenses/g77e-6bhs",
      "retrievedAt": "2026-12-26T08:00:31.144Z"
    }
  ],
  "source": "Oregon CCB Active Licenses (public domain); Washington L&I Contractor License Data (ODC Public Domain Dedication); Texas TDLR All Licenses (reused under https://www.tdlr.texas.gov/disclaimer.htm). Each record names its source."
}
```

Call it:

```sh
curl -X POST 'https://us-contractor-license-lookup-or-wa-tx.p.rapidapi.com/contractor-licenses' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: us-contractor-license-lookup-or-wa-tx.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"states": ["OR"], "licenseTypes": ["RGC"], "city": "Portland", "maxResults": 2}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.02 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/us-contractor-license-lookup-or-wa-tx and send it in the X-RapidAPI-Key header.

## Data source

Oregon CCB Active Licenses (public domain); Washington L&I Contractor License Data (ODC Public Domain Dedication); Texas TDLR All Licenses (reused under https://www.tdlr.texas.gov/disclaimer.htm). Each record names its source.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/us-contractor-license-lookup-or-wa-tx)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `search_contractor_licenses`)](https://dylanpulver.github.io/data-apis-mcp/)
- [Postman collection (public workspace)](https://www.postman.com/dylanryanpulver-959546/data-apis-screenshots-eu-tenders-contractor-licenses-domain-rank-sweden-jobs-wikipedia-pageviews/overview)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
