# data-apis-mcp (MCP server)

> An MCP server that gives AI assistants the eight APIs above, using your own RapidAPI key.

Page: https://dylanpulver.github.io/data-apis-mcp/

## What it does

An MCP server that gives AI assistants seven public-data tools and an AI review of GitHub pull requests. Each tool calls one API on RapidAPI with your own RapidAPI key, so calls are billed to your RapidAPI account. Every data API has a free Basic plan of 20 calls a month; the pull request checker's free plan has 2 checks a month, then US$1 a check.

No dependencies: one file, Node 18 or newer. MIT licensed. Listed in the official MCP Registry as io.github.dylanpulver/data-apis-mcp.

Tools: `screenshot_page`, `search_eu_tenders`, `search_contractor_licenses`, `domain_rank`, `search_sweden_jobs`, `wikipedia_pageviews`, `trade_balance`, `pr_check`, and `pr_check_result` (reads a review `pr_check` started but did not finish).

Without `RAPIDAPI_KEY` set, each tool returns a short message with the page to subscribe on.

The key goes only to `https://<api>.p.rapidapi.com` in the `X-RapidAPI-Key` header. Redirects are refused, so it is never sent to another host. The server writes nothing to disk and never logs your key, your arguments or the results.

## Install

Claude Desktop, Cursor, or any client that takes a JSON config:

```
{
  "mcpServers": {
    "data-apis": {
      "command": "npx",
      "args": ["-y", "github:dylanpulver/data-apis-mcp"],
      "env": { "RAPIDAPI_KEY": "your-rapidapi-key" }
    }
  }
}
```

Claude Code:

```
claude mcp add data-apis -e RAPIDAPI_KEY=your-rapidapi-key -- npx -y github:dylanpulver/data-apis-mcp
```

## Price

The server is free (MIT). Each tool's calls are billed by RapidAPI to your own account: every data API has a free Basic plan of 20 calls a month (hard limit), the pull request checker 2 checks a month, and a pay-per-use plan priced per call on its page.

## Where to get it

- [Source and install (GitHub)](https://github.com/dylanpulver/data-apis-mcp)
- [Official MCP Registry entry](https://registry.modelcontextprotocol.io/v0/servers?search=io.github.dylanpulver/data-apis-mcp)
- [Latest release with the one-click .mcpb bundle](https://github.com/dylanpulver/data-apis-mcp/releases/latest)
- [Website Screenshot API (scrolls first): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/full-page-screenshot-scrolls-first)
- [Website Screenshot API (scrolls first): page with an example](https://dylanpulver.github.io/website-screenshot-api/)
- [EU Tenders API (TED): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/eu-tender-search-ted)
- [EU Tenders API (TED): page with an example](https://dylanpulver.github.io/eu-tenders-api/)
- [Contractor License Lookup API (Oregon, Washington, Texas): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/us-contractor-license-lookup-or-wa-tx)
- [Contractor License Lookup API (Oregon, Washington, Texas): page with an example](https://dylanpulver.github.io/contractor-license-api/)
- [Domain Rank API (Majestic Million): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/domain-rank-checker-majestic-million)
- [Domain Rank API (Majestic Million): page with an example](https://dylanpulver.github.io/domain-rank-api/)
- [Sweden Jobs API (Platsbanken): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/sweden-job-ads-platsbanken)
- [Sweden Jobs API (Platsbanken): page with an example](https://dylanpulver.github.io/sweden-jobs-api/)
- [Wikipedia Pageviews API (trends and spikes): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/wikipedia-pageview-trends)
- [Wikipedia Pageviews API (trends and spikes): page with an example](https://dylanpulver.github.io/wikipedia-pageviews-api/)
- [Trade Balance by Country API (World Bank): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/trade-balance-by-country-world-bank)
- [Trade Balance by Country API (World Bank): page with an example](https://dylanpulver.github.io/trade-balance-api/)
- [Pull Request Fix Checker API for GitHub (AI review): key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/pull-request-fix-checker-for-github-ai-review)
- [Pull Request Fix Checker API for GitHub (AI review): page with an example](https://dylanpulver.github.io/pr-check-api/)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
