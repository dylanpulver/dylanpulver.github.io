# dylanpulver.github.io

Plain product pages for our data tools: eight REST APIs on RapidAPI, the MCP server data-apis-mcp, and five tools on the Apify Store.

- `tools.json`: the page text, taken from the live listings.
- `examples/examples.json`: real inputs and outputs from calls and runs, trimmed.
- `python3 build.py` writes `docs/` (HTML, a Markdown copy of each page, `llms.txt`, `llms-full.txt`, sitemap). GitHub Pages serves `docs/` from `main`.
- `factcheck/`: the Gemini fact-check rounds every page passed before it went up.

Change a page: edit `tools.json`, rebuild, rerun the fact-check, commit `docs/` with it.
