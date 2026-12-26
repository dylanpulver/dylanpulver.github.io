VERDICT: FAIL

### Open jobs from company hiring pages (Greenhouse and Lever)
1. page quote: "Long text fields are trimmed and marked."
source quote: no source (the raw example output contains no trimmed fields)
fix: cut "Long text fields are trimmed and marked."

2. page quote: "Call it:\n\n```sh\ncurl -X POST 'https://api.apify.com/v2/acts/dylanpulver~open-jobs/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"titleWords\": [\"software engineer\"], \"locations\": [\"remote us\"], \"companies\": [\"Affirm\"], \"maxResults\": 1, \"titleMatch\": \"any\", \"remoteOnly\": false, \"checkStillOpen\": true}'\n```"
source quote: no source
fix: cut the curl command block