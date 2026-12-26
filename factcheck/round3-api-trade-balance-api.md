VERDICT: FAIL
### Trade Balance by Country API (World Bank)
1. Page: `https://dylanpulver.github.io/data-apis-mcp/`, Source: no source, Fix: change to https://github.com/dylanpulver/data-apis-mcp
2. Page: `/trade-balance`, Source: no source, Fix: remove `/trade-balance`
3. Page: `-H 'X-RapidAPI-Host: trade-balance-by-country-world-bank.p.rapidapi.com' \`, Source: no source (Postman workspace explicitly excludes trade-balance), Fix: remove line
4. Page: `-X POST`, Source: no source, Fix: remove `-X POST`