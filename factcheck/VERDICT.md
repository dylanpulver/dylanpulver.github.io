# Fact-check verdict: PASS, all 13 pages (December 26th, 2026)

Checker: Gemini (gemini-3.1-pro-preview), one call per page. It read each page's Markdown against its sources:
the live Apify Store entries and listing readmes, the RapidAPI listing texts and live prices (read signed out),
the API specs, the MCP README and registry entry, and the raw outputs of the real example calls and runs.

- Round 1 (APIs): PASS. MCP: FAIL, 2 flags. A sentence about this site was cut and replaced by links. The registry link got its source (200, read signed out).
- Round 2 (Apify pages, MCP): MCP, PDF, image and Shopify PASS. Website and jobs FAIL: the "trimmed" note showed where nothing was trimmed (now only where true), and the Apify call command had no source (Apify API docs added; the command now uses /v2/actors/... with the Bearer header Apify recommends).
- Round 3 (all 13, final text): the six non-API pages PASS. The seven API pages FAIL on two missing sources only: the call path and POST method (from the API specs, now in the sources) and the link to our own MCP page (site navigation).
- Round 4 (the seven API pages, same text): PASS.

- Round 5 (December 27th, 2026; the new pull request checker page and the MCP page that now lists it): PASS on both, first try. Sources added: the checker's live RapidAPI listing text and pricing (free 2 checks a month, hard; US$1 a check), and the MCP README and tool names as published on GitHub main (the local checkout holds older work).

The rounds' files are beside this one. To recheck after an edit: `python3 factcheck/run.py <round> <folder with the Apify readmes> [api|mcp|actor]`.
