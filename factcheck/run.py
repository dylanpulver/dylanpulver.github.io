"""Gemini fact-check of the built pages against their sources, in three parts.
Usage: python3 factcheck/run.py <round> <scratch dir>"""
import json, os, sys, glob, subprocess, urllib.request, concurrent.futures as cf
rnd, S = sys.argv[1], sys.argv[2]
OPS = '/Users/dylanpulver/Repos/.claude/leads/autonomous-ops/research/outside-traffic/listings.md'
tools = json.load(open('tools.json'))['tools']
ex = json.load(open('examples/examples.json'))
store = json.loads(subprocess.run(['curl', '-s', 'https://api.apify.com/v2/store?username=dylanpulver&limit=50'], capture_output=True, text=True).stdout)['data']['items']
pricing = """RapidAPI pricing pages read signed out 2026-12-26 (plan, monthly quota, limit type; per-call price):
domain-rank: FREE 20 hard; PERUSE 0.02 / eu-tenders: FREE 20 hard; PERUSE 0.1 / screenshot: FREE 20 hard; PERUSE 0.015
sweden-jobs: FREE 20 hard; PERUSE 0.02 / trade-balance: FREE 20 hard; PERUSE 0.00115 / contractor-licenses: FREE 20 hard; PERUSE 0.02
wikipedia-pageviews: FREE 20 hard; PERUSE 0.1
pr-check (read signed out 2026-12-27; quota and price on its own object "Pull request checks": "One POST /pr-check call: one pull request reviewed. Reading a result with GET is not counted."): FREE 2 hard; PERUSE 1"""
prc = json.load(open('/Users/dylanpulver/Repos/marketplace-gateway/docs/openapi/pr-check.json'))['info']['description']
tb = json.load(open('/Users/dylanpulver/Repos/marketplace-gateway/docs/openapi/trade-balance.json'))['info']['description']
mcp_main = lambda f: subprocess.run(['git', '-C', '/Users/dylanpulver/Repos/data-apis-mcp', 'show', 'origin/main:' + f], capture_output=True, text=True, check=True).stdout   # the published server, not the local checkout
mcp = mcp_main('README.md')
def pages(kind):
    return '\n\n'.join(open(f"docs/{t['slug']}/index.md").read() for t in tools if t['kind'] == kind)
parts = {
 **{('api:' + t['slug']): (open(f"docs/{t['slug']}/index.md").read(),
     [open(OPS).read(), 'trade-balance spec description:\n' + tb, 'pr-check spec description (its RapidAPI listing text, live):\n' + prc, pricing, 'MCP README (tool names):\n' + mcp,
      'Postman public workspace holds six collections (all but trade-balance): ' + json.load(open('tools.json'))['site']['postman'],
      'OpenAPI spec for this API (live on RapidAPI): server https://' + t['host'] + ', operations: ' + json.dumps({p: list(o) for p, o in json.load(open(f"/Users/dylanpulver/Repos/marketplace-gateway/docs/openapi/{t['example']}.json"))['paths'].items()}),
      'The raw example output below came from exactly this request on ' + str((ex.get(t['example']) or {}).get('date')) + ', which returned HTTP 200: POST https://' + t['host'] + t['path'] + ' with headers X-RapidAPI-Key, X-RapidAPI-Host: ' + t['host'] + ', Content-Type: application/json, and the example input as the JSON body.',
      'Raw example output:\n' + json.dumps(ex.get(t['example']), ensure_ascii=False)])
    for t in tools if t['kind'] == 'api'},
 'mcp': (pages('mcp'), [mcp, pricing, 'MCP tools.json names: ' + ', '.join(x['name'] for x in json.loads(mcp_main('tools.json'))), 'Official MCP registry: GET https://registry.modelcontextprotocol.io/v0/servers?search=io.github.dylanpulver/data-apis-mcp returned 200 on 2026-12-26, signed out, with servers[0].server.name = io.github.dylanpulver/data-apis-mcp, version 0.1.0. Repo licence file: MIT. Links to pages on this same site (dylanpulver.github.io/<slug>/) are navigation and need no source.']),
 **{('actor:' + t['slug']): (open(f"docs/{t['slug']}/index.md").read(),
     ['Apify Store live API entry:\n' + json.dumps([{k: i.get(k) for k in ('name','title','description','currentPricingInfo')} for i in store if i['name'] == t['actor_id'].split('~')[1]], ensure_ascii=False, indent=1),
      'Apify listing readme (live build):\n' + open(f"{S}/readmes/{t['actor_id'].split('~')[1]}.md").read(),
      'Apify API docs (docs.apify.com/api/v2, read 2026-12-26): POST https://api.apify.com/v2/actors/:actorId/run-sync-get-dataset-items runs a specific Actor and returns its dataset items; the POST payload is passed as INPUT to the Actor; actorId is the username and Actor name separated by a tilde (~); authenticate with the Authorization header as Bearer <token> (recommended). If the run exceeds 300 seconds the response is 408.',
      'Raw example output (before trimming):\n' + json.dumps(ex.get(t['example'], 'none: the page uses the listing readme example'), ensure_ascii=False)[:30000]])
    for t in tools if t['kind'] == 'actor'},
}
INSTR = """You are a strict fact-checker. Below are product pages (PAGES) we are about to publish, and the SOURCES they must rest on.
Check each factual claim (what the tool does, limits, fields, prices, free plans, data sources and licences, links, example inputs and outputs) against the SOURCES. A claim passes only if a source states it or it follows directly; rewording is fine. Flag: claims with no source or that contradict one; any price or limit that differs; any example output not in the raw outputs or changed other than trimming marked '…(trimmed)' or an expiring link marked as removed; overstatement ('always', 'guaranteed', 'best'). An example labelled as made up from the listing is fine if it matches the listing. Footer lines naming the sellers, the llms.txt link, and links to other pages of this same site (https://dylanpulver.github.io/<slug>/) are navigation and need no source.
Reply exactly: first line 'VERDICT: PASS' or 'VERDICT: FAIL'. Then '### <page name>' per page with 'OK' or numbered problems: page quote, source quote (or 'no source'), fix (prefer cutting words)."""
def run(key):
    pg, src = parts[key]
    prompt = f"{INSTR}\n\n=== PAGES ===\n{pg}\n\n=== SOURCES ===\n" + '\n\n---\n\n'.join(src)
    body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.1}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-pro-preview:streamGenerateContent?alt=sse&key={os.environ['GEMINI_API_KEY']}",
                                 data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    txt = ''
    with urllib.request.urlopen(req, timeout=1500) as resp:
        for line in resp:
            line = line.decode().strip()
            if line.startswith('data: '):
                c = json.loads(line[6:]).get('candidates', [{}])[0].get('content', {})
                txt += ''.join(p.get('text', '') for p in c.get('parts', []) if not p.get('thought'))
    open(f"factcheck/round{rnd}-{key.replace(':', '-')}.md", 'w').write(txt)
    return key, txt.splitlines()[0] if txt else 'EMPTY'
keys = [k for k in parts if any(k.startswith(a) for a in sys.argv[3].split(','))] if len(sys.argv) > 3 else list(parts)
with cf.ThreadPoolExecutor(6) as pool:
    for key, first in pool.map(run, keys):
        print(key, first)
