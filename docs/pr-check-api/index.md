# Pull Request Fix Checker API for GitHub (AI review)

> Send a public GitHub pull request URL. An AI reviewer lists points worth a look: reasons tied to files and named inputs the change may still get wrong.

Page: https://dylanpulver.github.io/pr-check-api/

## What it does

An AI reviewer (OpenAI gpt-6.2-sol) reads a public GitHub pull request and lists points worth a look, with named inputs it believes the change may still get wrong. It also gives a label, `fixes`, `does_not_fix` or `unsure`, but in our 60-PR test the label alone did not tell good fixes from bad. It says `does_not_fix` when the change does not fix what it claims, breaks another input, has a test that passes for the wrong reason, or claims more than it does.

It reads the pull request's title, the first 8,000 characters of its description, up to three issues in the same repository that the description links (up to 6,000 characters each), the patches GitHub supplies, and selected changed files and tests where space permits; some may be shortened or left out.

The answer has a short summary, the claim it checked, one to five reasons with file and line where available, a specific input it believes would fail when it found one (not run), and the tests it examined. The row also lists the GitHub CI results available for the head commit; the reviewer does not see them, and nothing runs the tests.

Read-only: it never comments, pushes or writes to the repository. Public repositories only. A pull request that changes more than 300 files, or whose review material does not fit the review's space, is refused with a 422, and so is one with no readable patch.

The call waits up to about 140 seconds. If the review is not done by then, the answer is 202 with a `runId`: GET `/pr-check?runId=...` every 30 seconds or so while it returns 202. Ten test runs on Apify took about 19 to 35 seconds.

Tested on three real public pull requests on December 26th, 2026: dotnet/aspnetcore #67075 came back `does_not_fix`, naming the same gap the maintainers gave in their later revert; python/cpython #164496 came back `fixes`; grafana/grafana #123476 came back `does_not_fix`. On December 31st, 2026 we ran it on 60 more real pull requests, picked before any run: 30 later reverted and 30 still in place after 60 days. It said `does_not_fix` on 18 of the 30 reverted ones and also on 18 of the 30 good ones, so the label alone does not tell a bad fix from a good one. The detail holds up better: on 16 of its 18 catches among the reverted ones, the problem it named matched the revert's own reason, fully or in part. Use the answer as a list of points worth a look, never as a merge button.

## Example

A real call through RapidAPI on 2026-12-27.

Input:

```json
{
  "pullRequest": "https://github.com/grafana/grafana/pull/123476"
}
```

Output:

```json
{
  "count": 1,
  "results": [
    {
      "pullRequest": "https://github.com/grafana/grafana/pull/123476",
      "repo": "grafana/grafana",
      "number": 123476,
      "title": "Stars: Fix silent data loss from colliding synthetic dashboard_id values",
      "state": "merged",
      "verdict": "does_not_fix",
      "summary": "The atomic counter removes the random offset but does not prevent duplicate synthetic IDs, so a star can still be silently dropped.",
      "claim": "The PR claims to prevent silent star loss by guaranteeing that synthetic dashboard IDs are unique within a process.",
      "reasons": [
        {
          "point": "If the wall clock moves back one microsecond between inserts, the counter increment exactly cancels the clock change and both inserts get the same ID.",
          "file": "pkg/services/star/starimpl/xorm_store.go",
          "line": 50
        },
        {
          "point": "Even with a steady clock, a call can read the earlier timestamp but increment the counter second, producing the same sum as a concurrent call.",
          "file": "pkg/services/star/starimpl/xorm_store.go",
          "line": 50
        },
        {
          "point": "The synchronous assertion checks that two ordinary inserts are visible but does not force a clock rollback or a concurrent interleaving.",
          "file": "pkg/storage/unified/migrations/testcases/stars.go",
          "line": 87
        }
      ],
      "brokenInput": "With an empty star table and counter 0, call Add twice with UserID=1, OrgID=1, and DashboardID=0: first with DashboardUID=\"dash-1\" at UnixMicro=1700000000000001, then with DashboardUID=\"dash-2\" at UnixMicro=1700000000000000 after a clock rollback; both get dashboard_id=1700000000000002, so the second star is dropped.",
      "testsRead": [
        {
          "file": "pkg/storage/unified/migrations/testcases/stars.go",
          "checks": "Setup immediately checks that each user has two stars, and Verify checks for both expected dashboard UIDs when the migrated resource should exist.",
          "provesFix": false
        }
      ],
      "testsChanged": [],
      "ciChecks": [],
      "ciChecksCut": false,
      "filesRead": [
        "pkg/services/star/starimpl/xorm_store.go",
        "pkg/storage/unified/migrations/testcases/stars.go"
      ],
      "filesCut": [],
      "filesLeftOut": [],
      "skipped": null,
      "model": "gpt-6.2-sol",
      "checkedAt": "2026-12-28T02:06:53.918Z"
    }
  ],
  "source": "Public pull request data and file contents from GitHub. The answer is an AI review (OpenAI gpt-6.2-sol): check the cited lines and named inputs yourself before you merge."
}
```

Call it:

```sh
curl -X POST 'https://pull-request-fix-checker-for-github-ai-review.p.rapidapi.com/pr-check' \
  -H 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  -H 'X-RapidAPI-Host: pull-request-fix-checker-for-github-ai-review.p.rapidapi.com' \
  -H 'Content-Type: application/json' \
  -d '{"pullRequest": "https://github.com/grafana/grafana/pull/123476"}'
```

## Price

Sold on RapidAPI: a free plan of 2 checks a month (hard limit), or US$1 a check on the pay-per-use plan (each POST /pr-check is one check; reading a result with GET is not counted as a check). Get a key at https://rapidapi.com/dylanryanpulver/api/pull-request-fix-checker-for-github-ai-review and send it in the X-RapidAPI-Key header.

## Data source

Public pull request data and file contents from GitHub. The answer is an AI review (OpenAI gpt-6.2-sol): check the cited lines and named inputs yourself before you merge.

## Where to get it

- [Buy and get a key on RapidAPI](https://rapidapi.com/dylanryanpulver/api/pull-request-fix-checker-for-github-ai-review)
- [Use it from an AI assistant: the MCP server data-apis-mcp (tool `pr_check`)](https://dylanpulver.github.io/data-apis-mcp/)

---
Sold by dylanryanpulver on RapidAPI and dylanpulver on the Apify Store. Machine-readable list: https://dylanpulver.github.io/llms.txt
