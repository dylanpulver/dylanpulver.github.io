# Open jobs from company hiring pages (Greenhouse and Lever)

> Search Greenhouse and Lever jobs by title, company, location and date, with direct links.

Page: https://dylanpulver.github.io/open-jobs/

## What it does

Search Greenhouse and Lever jobs by title, company, location and date. Get job facts and direct links. Free Apify plans get up to 25 jobs per run.

Each result has a job title, employer and link. Follow the link for the description and to apply. This tool does not cover Workday or Ashby.

Coverage measured on December 20, 2026, in the index: Greenhouse 5,591 boards and 190,668 jobs; Lever 301 boards and 20,627 jobs. The counts are snapshots.

Title words and phrases match anywhere in the title, ignoring case. Use `companies` for exact names and `locations` for parts of a place name. Results start with the newest posting dates. The default is 100 results and the maximum is 5,000, subject to your plan and spending limit.

The index is designed for a daily refresh. By default each result gets a live check before delivery; closed jobs and jobs that cannot be confirmed are skipped. A job may close after a check.

The board directory comes from storesignalhq/ats-job-boards (https://github.com/storesignalhq/ats-job-boards), licensed under CC BY 4.0.

## Example

A real run on Apify on 2026-12-21.

Input:

```json
{
  "titleWords": [
    "software engineer"
  ],
  "locations": [
    "remote us"
  ],
  "companies": [
    "Affirm"
  ],
  "maxResults": 1,
  "titleMatch": "any",
  "remoteOnly": false,
  "checkStillOpen": true
}
```

Output:

```json
[
  {
    "id": "8230078003",
    "source": "greenhouse",
    "company": "Affirm",
    "title": "Senior Software Engineer, Backend (Code Standards)",
    "location": "Remote US",
    "posted": "2026-12-18T21:32:07.000Z",
    "updated": "2026-12-18T21:32:07.000Z",
    "link": "https://job-boards.greenhouse.io/affirm/jobs/8230078003",
    "firstSeen": "2026-12-20T21:39:07.447Z",
    "checkedAt": "2026-12-21T00:05:55.657Z",
    "checkedBy": "live"
  }
]
```

Call it:

```sh
curl -X POST 'https://api.apify.com/v2/actors/dylanpulver~open-jobs/run-sync-get-dataset-items' \
  -H 'Authorization: Bearer YOUR_APIFY_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"titleWords": ["software engineer"], "locations": ["remote us"], "companies": ["Affirm"], "maxResults": 1, "titleMatch": "any", "remoteOnly": false, "checkStillOpen": true}'
```

## Price

US$0.002 per returned job, on the Apify Store. A thousand results cost US$2.00. Skipped duplicates cost nothing. With the live check on (the default), closed jobs cost nothing. Free Apify plans get up to 25 jobs per run.

## Where to get it

- [Run it on the Apify Store](https://apify.com/dylanpulver/open-jobs)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
