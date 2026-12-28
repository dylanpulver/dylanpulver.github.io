#!/usr/bin/env python3
"""Build the site from tools.json and examples/examples.json into docs/.

Every page exists twice: as plain HTML (index.html) and as Markdown (index.md),
so people, crawlers and agents read the same text. llms.txt lists them all.
Run: python3 build.py
"""
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
DATA = json.loads((ROOT / "tools.json").read_text())
EXAMPLES = json.loads((ROOT / "examples" / "examples.json").read_text())
SITE = DATA["site"]
BASE = SITE["base"]
TOOLS = DATA["tools"]
ILLUSTRATIVE = DATA["illustrative_examples"]

CSS = """
body{font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#1b1b1b;background:#fff}
h1{font-size:1.7rem;line-height:1.25;margin:.2rem 0 .4rem}h2{font-size:1.15rem;margin:2rem 0 .5rem}
p.tag{font-size:1.1rem;color:#444;margin-top:0}a{color:#0b57d0}
pre{background:#f5f5f4;border:1px solid #e4e4e2;padding:.8rem;overflow:auto;font-size:.82rem;line-height:1.45;border-radius:6px}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.9em}
ul.links li{margin:.25rem 0}nav{font-size:.9rem;margin-bottom:1.2rem}
.price{background:#f0f6ff;border-left:3px solid #0b57d0;padding:.6rem .8rem}
footer{margin-top:3rem;font-size:.85rem;color:#555;border-top:1px solid #e4e4e2;padding-top:1rem}
table{border-collapse:collapse}td{padding:.2rem .6rem .2rem 0;vertical-align:top}
@media (prefers-color-scheme:dark){body{background:#121212;color:#e6e6e6}p.tag{color:#bbb}a{color:#8ab4f8}
pre{background:#1e1e1e;border-color:#333}.price{background:#16233a}footer{color:#aaa;border-color:#333}}
"""


def inline_code(text):
    """Escape text, then turn `code` spans into <code>."""
    parts = text.split("`")
    out = []
    for i, part in enumerate(parts):
        esc = html.escape(part)
        out.append(f"<code>{esc}</code>" if i % 2 else esc)
    return "".join(out)


def page_url(tool):
    return f"{BASE}/{tool['slug']}/"


def price_text(tool):
    if tool.get("price_text"):
        return tool["price_text"]
    if tool["kind"] == "api":
        return (f"Sold on RapidAPI: a free plan of 20 calls a month (hard limit), or US${tool['price']} a call "
                f"on the pay-per-use plan. Get a key at {tool['rapidapi']} and send it in the X-RapidAPI-Key header.")
    return tool["price_text"]


def example_for(tool):
    """Return (note, input, output) for the tool's example."""
    key = tool.get("example")
    if key in EXAMPLES:
        ex = EXAMPLES[key]
        note = f"A real {ex['how']} on {ex['date']}."
        if "…(trimmed)" in json.dumps(ex["output"], ensure_ascii=False) or "(link removed" in json.dumps(ex["output"], ensure_ascii=False):
            note += " Long text fields are trimmed and marked."
        return note, ex["input"], ex["output"]
    if key in ILLUSTRATIVE:
        ex = ILLUSTRATIVE[key]
        return ex["note"], ex["input"], ex["output"]
    return None


def call_snippet(tool, inp):
    body = json.dumps(inp, ensure_ascii=False)
    if tool["kind"] == "api":
        return ("curl -X POST 'https://{h}{p}' \\\n  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \\\n"
                "  -H 'X-RapidAPI-Host: {h}' \\\n  -H 'Content-Type: application/json' \\\n  -d '{b}'").format(
                    h=tool["host"], p=tool["path"], b=body)
    if tool["kind"] == "actor":
        return ("curl -X POST 'https://api.apify.com/v2/actors/{a}/run-sync-get-dataset-items' \\\n"
                "  -H 'Authorization: Bearer YOUR_APIFY_TOKEN' \\\n"
                "  -H 'Content-Type: application/json' \\\n  -d '{b}'").format(a=tool["actor_id"], b=body)
    return None


def links(tool):
    out = []
    if tool["kind"] == "api":
        out.append(("Buy and get a key on RapidAPI", tool["rapidapi"]))
        out.append((f"Use it from an AI assistant: the MCP server data-apis-mcp (tool `{tool['mcp_tool']}`)", f"{BASE}/data-apis-mcp/"))
        if tool.get("postman", True):
            out.append(("Postman collection (public workspace)", SITE["postman"]))
    elif tool["kind"] == "actor":
        out.append(("Run it on the Apify Store", tool["apify"]))
    else:
        out.append(("Source and install (GitHub)", SITE["mcp_repo"]))
        out.append(("Official MCP Registry entry", SITE["mcp_registry"]))
        out.append(("Latest release with the one-click .mcpb bundle", SITE["mcp_repo"] + "/releases/latest"))
        for t in TOOLS:
            if t["kind"] == "api":
                out.append((f"{t['name']}: key on RapidAPI", t["rapidapi"]))
                out.append((f"{t['name']}: page with an example", page_url(t)))
    return out


def jsonld(tool):
    d = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": tool["name"],
        "description": tool["summary"],
        "url": page_url(tool),
        "applicationCategory": "DeveloperApplication",
        "operatingSystem": "Web",
        "keywords": ", ".join(tool["keywords"]),
    }
    if tool["kind"] == "api":
        d["offers"] = {"@type": "Offer", "price": tool["price"], "priceCurrency": "USD",
                       "description": tool.get("offer_note", "per call on the pay-per-use plan; free plan of 20 calls a month")}
        d["sameAs"] = [tool["rapidapi"]]
    elif tool["kind"] == "actor":
        d["sameAs"] = [tool["apify"]]
    else:
        d["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
        d["sameAs"] = [SITE["mcp_repo"]]
    return json.dumps(d, ensure_ascii=False, indent=1)


def head(title, desc, url):
    return (f"<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            f"<title>{html.escape(title)}</title>\n<meta name=\"description\" content=\"{html.escape(desc)}\">\n"
            f"<link rel=\"canonical\" href=\"{url}\">\n<style>{CSS}</style>\n")


FOOTER_TEXT = (f"Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. "
               f"Machine-readable list: {BASE}/llms.txt")


def render_tool(tool):
    url = page_url(tool)
    ex = example_for(tool)
    h = [head(f"{tool['name']}: {tool['tagline']}", tool["summary"], url)]
    h.append(f"<link rel=\"alternate\" type=\"text/markdown\" href=\"{url}index.md\">\n")
    h.append(f"<script type=\"application/ld+json\">\n{jsonld(tool)}\n</script>\n</head>\n<body>\n")
    h.append(f"<nav><a href=\"{BASE}/\">All tools</a> · <a href=\"index.md\">This page as Markdown</a></nav>\n<main>\n")
    h.append(f"<h1>{html.escape(tool['name'])}</h1>\n<p class=\"tag\">{inline_code(tool['tagline'])}</p>\n")
    h.append(f"<h2>What it does</h2>\n<p>{inline_code(tool['summary'])}</p>\n")
    for p in tool["details"]:
        h.append(f"<p>{inline_code(p)}</p>\n")
    if ex:
        note, inp, outp = ex
        h.append(f"<h2>Example</h2>\n<p>{html.escape(note)}</p>\n<h3>Input</h3>\n<pre><code>{html.escape(json.dumps(inp, ensure_ascii=False, indent=2))}</code></pre>\n")
        h.append(f"<h3>Output</h3>\n<pre><code>{html.escape(json.dumps(outp, ensure_ascii=False, indent=2))}</code></pre>\n")
        snip = call_snippet(tool, inp)
        if snip:
            h.append(f"<h3>Call it</h3>\n<pre><code>{html.escape(snip)}</code></pre>\n")
    if tool.get("install"):
        h.append("<h2>Install</h2>\n")
        for i in tool["install"]:
            h.append(f"<p>{html.escape(i['label'])}:</p>\n<pre><code>{html.escape(i['code'])}</code></pre>\n")
    h.append(f"<h2>Price</h2>\n<p class=\"price\">{html.escape(price_text(tool))}</p>\n")
    if tool.get("data"):
        h.append(f"<h2>Data source</h2>\n<p>{html.escape(tool['data'])}</p>\n")
    h.append("<h2>Where to get it</h2>\n<ul class=\"links\">\n")
    for label, href in links(tool):
        h.append(f"<li><a href=\"{href}\">{inline_code(label)}</a><br><code>{html.escape(href)}</code></li>\n")
    h.append("</ul>\n</main>\n")
    h.append(f"<footer>{html.escape(FOOTER_TEXT)}</footer>\n</body>\n</html>\n")
    return "".join(h)


def md_tool(tool):
    ex = example_for(tool)
    m = [f"# {tool['name']}\n\n> {tool['tagline']}\n\nPage: {page_url(tool)}\n\n## What it does\n\n{tool['summary']}\n\n"]
    m += [p + "\n\n" for p in tool["details"]]
    if ex:
        note, inp, outp = ex
        m.append(f"## Example\n\n{note}\n\nInput:\n\n```json\n{json.dumps(inp, ensure_ascii=False, indent=2)}\n```\n\n")
        m.append(f"Output:\n\n```json\n{json.dumps(outp, ensure_ascii=False, indent=2)}\n```\n\n")
        snip = call_snippet(tool, inp)
        if snip:
            m.append(f"Call it:\n\n```sh\n{snip}\n```\n\n")
    if tool.get("install"):
        m.append("## Install\n\n")
        for i in tool["install"]:
            m.append(f"{i['label']}:\n\n```\n{i['code']}\n```\n\n")
    m.append(f"## Price\n\n{price_text(tool)}\n\n")
    if tool.get("data"):
        m.append(f"## Data source\n\n{tool['data']}\n\n")
    m.append("## Where to get it\n\n")
    m += [f"- [{label}]({href})\n" for label, href in links(tool)]
    m.append(f"\n---\n{FOOTER_TEXT}\n")
    return "".join(m)


def render_index():
    url = BASE + "/"
    h = [head(SITE["title"] + ": APIs, an MCP server and Apify tools", SITE["intro"], url)]
    h.append(f"<link rel=\"alternate\" type=\"text/markdown\" href=\"{BASE}/index.md\">\n</head>\n<body>\n<main>\n")
    h.append(f"<h1>{html.escape(SITE['title'])}</h1>\n<p class=\"tag\">{html.escape(SITE['intro'])}</p>\n")
    for g in DATA["groups"]:
        h.append(f"<h2>{html.escape(g['title'])}</h2>\n<ul class=\"links\">\n")
        for t in TOOLS:
            if t["kind"] == g["key"]:
                h.append(f"<li><a href=\"{t['slug']}/\">{html.escape(t['name'])}</a>: {inline_code(t['tagline'])}</li>\n")
        h.append("</ul>\n")
    h.append(f"<p>For agents: <a href=\"llms.txt\">llms.txt</a> lists every page; <a href=\"llms-full.txt\">llms-full.txt</a> has them all in one file. Every page also has a Markdown copy at <code>&lt;page&gt;/index.md</code>.</p>\n")
    h.append(f"</main>\n<footer>{html.escape(FOOTER_TEXT)}</footer>\n</body>\n</html>\n")
    return "".join(h)


def md_index():
    m = [f"# {SITE['title']}\n\n> {SITE['intro']}\n\n"]
    for g in DATA["groups"]:
        m.append(f"## {g['title']}\n\n")
        m += [f"- [{t['name']}]({page_url(t)}index.md): {t['tagline']}\n" for t in TOOLS if t["kind"] == g["key"]]
        m.append("\n")
    return "".join(m)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / ".nojekyll").write_text("")
    (OUT / "index.html").write_text(render_index())
    (OUT / "index.md").write_text(md_index())
    full = [md_index()]
    for t in TOOLS:
        d = OUT / t["slug"]
        d.mkdir()
        (d / "index.html").write_text(render_tool(t))
        md = md_tool(t)
        (d / "index.md").write_text(md)
        full.append("\n\n" + md)
    (OUT / "llms.txt").write_text(md_index() + f"## Optional\n\n- [All pages in one file]({BASE}/llms-full.txt)\n")
    (OUT / "llms-full.txt").write_text("".join(full))
    urls = [BASE + "/"] + [page_url(t) for t in TOOLS]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"built {len(TOOLS)} tool pages into {OUT}")


if __name__ == "__main__":
    main()
