# Shopify store policy checker

> Find conflicting answers across a Shopify store's policies and help pages, with exact quotes and links.

Page: https://dylanpulver.github.io/shopify-policy-checker/

## What it does

Compare Shopify store policies and help pages with exact quotes and links. Find conflicting answers, possible email typos and blank policies.

Enter the public address of each Shopify store you want to check. It reads up to 12 pages per store: the home page, refund policy, shipping policy, terms of service and contact information, plus the store's own `/pages/` addresses linked from the home page that mention FAQs, shipping, delivery, returns, refunds, exchanges, warranties or contact details. It respects robots.txt.

It looks for different answers about return and refund windows, exchanges, free shipping minimums, shipping costs, shipping times, warranties and contact details. It also flags blank policies and email domains that differ from the store domain by one missing, extra, changed or swapped letter.

OpenAI reads the public page text and reviews proposed conflicts a second time. Both quotes must appear word for word in the text read from the linked pages.

It reads the HTML and misses text loaded only by JavaScript. It does not test checkout, inspect private pages or decide which rule is correct. Findings are leads: open the two links in each finding and read the quotes in context before changing a page.

## Example

This example is the one in the Apify listing: a made-up store, to show the shape of a row with one finding.

Input:

```json
{
  "stores": [
    "https://bristlefern.example"
  ]
}
```

Output:

```json
{
  "store": "https://bristlefern.example",
  "checkedAt": "2026-11-03T16:20:00.000Z",
  "pagesRead": [
    "https://bristlefern.example/",
    "https://bristlefern.example/policies/shipping-policy",
    "https://bristlefern.example/pages/parcel-faq"
  ],
  "conflicts": [
    {
      "topic": "shipping cost",
      "a": {
        "quote": "Standard delivery anywhere in Ireland costs €4.",
        "url": "https://bristlefern.example/policies/shipping-policy"
      },
      "b": {
        "quote": "We charge €6 for standard delivery in Ireland.",
        "url": "https://bristlefern.example/pages/parcel-faq"
      },
      "why": "The same delivery service costs €4 on one page and €6 on the other."
    }
  ],
  "emailSlips": [],
  "blankPolicies": [],
  "status": "checked",
  "note": "Only the listed pages were read. Check findings in context."
}
```

Call it:

```sh
curl -X POST 'https://api.apify.com/v2/actors/dylanpulver~store-check/run-sync-get-dataset-items' \
  -H 'Authorization: Bearer YOUR_APIFY_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"stores": ["https://bristlefern.example"]}'
```

## Price

US$0.50 per completed store check, on the Apify Store, even if the check finds no conflicts. Blocked, missing or unrecognized stores and failed comparisons cost nothing. Free Apify plans can check one store per run.

## Where to get it

- [Run it on the Apify Store](https://apify.com/dylanpulver/store-check)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
