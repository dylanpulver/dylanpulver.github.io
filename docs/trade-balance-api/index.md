# Trade Balance by Country API (World Bank)

> External balance on goods and services (current USD) by country, newest years first.

Page: https://dylanpulver.github.io/trade-balance-api/

## What it does

Get the external balance on goods and services (current USD) for a country, newest years first. Each row has country, year, value and change from the previous calendar year in the same units.

Newest years first. Each row has country, year, value and change from the previous calendar year in the same units. Missing prior years give null change.

Each call returns up to 10 rows (set `maxResults` from 1 to 10; the default is 10). Keep the `source` credit when you share results.

## Example

A real call through RapidAPI on 2026-12-26.

Input:

```json
{
  "country": "DEU",
  "maxResults": 3
}
```

Output:

```json
{
  "count": 3,
  "results": [
    {
      "country": "DEU",
      "year": 2025,
      "value": 113361038312.549,
      "change": -56289111598.388016,
      "source": "Adapted from World Bank, World Development Indicators, External balance on goods and services (current USD) (https://data.worldbank.org/indicator/NE.RSB.GNFS.CD), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Annual differences calculated."
    },
    {
      "country": "DEU",
      "year": 2024,
      "value": 169650149910.937,
      "change": 1693450203.0910034,
      "source": "Adapted from World Bank, World Development Indicators, External balance on goods and services (current USD) (https://data.worldbank.org/indicator/NE.RSB.GNFS.CD), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Annual differences calculated."
    },
    {
      "country": "DEU",
      "year": 2023,
      "value": 167956699707.846,
      "change": 81312910810.95851,
      "source": "Adapted from World Bank, World Development Indicators, External balance on goods and services (current USD) (https://data.worldbank.org/indicator/NE.RSB.GNFS.CD), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Annual differences calculated."
    }
  ],
  "source": "Adapted from World Bank, World Development Indicators, External balance on goods and services (current USD) (https://data.worldbank.org/indicator/NE.RSB.GNFS.CD), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Annual differences calculated."
}
```

Call it:

```sh
curl -X POST 'https://trade-balance-by-country-world-bank.p.rapidapi.com/trade-balance' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: trade-balance-by-country-world-bank.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"country": "DEU", "maxResults": 3}'
```

## Price

Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US$0.00115 a call on the pay-per-use plan. Get a key at https://rapidapi.com/dylanryanpulver/api/trade-balance-by-country-world-bank and send it in the X-RapidAPI-Key header.

## Data source

Adapted from World Bank, World Development Indicators, External balance on goods and services (current USD) (https://data.worldbank.org/indicator/NE.RSB.GNFS.CD), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Annual differences calculated.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/trade-balance-by-country-world-bank)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `trade_balance`)](https://dylanpulver.github.io/data-apis-mcp/)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
