#!/usr/bin/env bash
# Set APIFY_TOKEN in your environment before use. Each --buy creates one paid run.
#   bash curl.sh iimjobs --buy 0.26
#   bash curl.sh csv --buy 0.51
#   bash curl.sh async --buy 1.00
#   bash curl.sh --read RUN_ID
# Sync requests wait for up to 300 seconds. After a timeout, check Runs before buying again.
# 'async' and '--read' use Python 3.10+ and the adjacent run_sync.py to download every JSON page.
#
# | actor                           | actor id          |
# | data_daemon~iimjobs-jobs-scraper        | fEBnL9mUQr81TGuh4 |
# | data_daemon~hirist-jobs-scraper         | z2fAtS4KgvaqkK85b |
# | data_daemon~oracle-hcm-jobs-scraper     | ADeJJ5VJCcUqYI87X |
# | data_daemon~india-ipo-tracker           | Q8tYzzX5YLgPLbQu4 |
# | data_daemon~tickertape-stocks-scraper   | LjrpONBpsSkqWrHs5 |
# | data_daemon~dubai-property-transactions | fSoMCyHMdU0YHp4kk |
# | data_daemon~uk-gazette-insolvency-notices | 4We8IBpLtJp6OkQd8 |
# | data_daemon~foundit-jobs-scraper        | UdAJvB5H72gNbfQfM |
# | data_daemon~instahyre-jobs-scraper      | GMe0nzJEhMj9PV8Mb |
# | data_daemon~luma-events-scraper         | 51GnTTp3L9zzrKcb7 |
set -euo pipefail
API=https://api.apify.com/v2
usage() {
  echo "Use $0 iimjobs|hirist|foundit|instahyre|oracle|ipo|tickertape|dubai|gazette|luma|csv|async --buy USD_LIMIT" >&2
  echo "Or $0 --read RUN_ID" >&2
  exit 2
}

if [[ ${1:-} == --read || ${1:-} == async ]]; then
  reader="$(dirname "$0")/run_sync.py"
  if [[ ! -f "$reader" ]] || ! python -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
    echo "Place run_sync.py next to this script and install Python 3.10+ first." >&2
    exit 2
  fi
  if [[ $1 == --read ]]; then
    [[ $# == 2 ]] || usage
    exec python "$reader" --read "$2"
  fi
fi

[[ $# == 3 && $2 == --buy ]] || usage
limit=$3
[[ $limit =~ ^[0-9]+([.][0-9]{1,2})?$ && $limit =~ [1-9] ]] || usage
: "${APIFY_TOKEN:?Set APIFY_TOKEN first}"
lost() {
  echo "Check Runs in Apify Console before ordering again. Use bash curl.sh --read RUN_ID for JSON." >&2
  exit 1
}
run_sync() {
  curl -q -fsS -X POST "$API/acts/$1/run-sync-get-dataset-items?clean=1&maxTotalChargeUsd=$limit${3:-}" \
    -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
    -d "$2" || lost
}

case "${1:-help}" in
  iimjobs)   run_sync data_daemon~iimjobs-jobs-scraper '{"queries":["product manager"],"locations":["Bangalore","Mumbai"],"postedWithinDays":7,"includeDescription":true,"maxJobsPerQuery":50}' ;;
  hirist)    run_sync data_daemon~hirist-jobs-scraper  '{"queries":["python developer"],"locations":["Bangalore"],"postedWithinDays":7,"includeDescription":true,"maxJobsPerQuery":50}' ;;
  oracle)    run_sync data_daemon~oracle-hcm-jobs-scraper '{"careerSiteUrls":["https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/requisitions"],"keyword":"engineer","postedWithinDays":30,"includeDetails":true,"maxJobsPerSite":100}' ;;
  ipo)       run_sync data_daemon~india-ipo-tracker '{"reports":["currentIpos"],"category":"all","maxItems":20}' ;;
  tickertape) run_sync data_daemon~tickertape-stocks-scraper '{"mode":"index","indexSid":"NIFTY 50"}' ;;
  dubai)     run_sync data_daemon~dubai-property-transactions '{"transactionGroup":"sales","maxItems":500}' ;;
  gazette)   run_sync data_daemon~uk-gazette-insolvency-notices '{"noticeTypes":["2450"],"includeLinkedData":true,"maxItems":100}' ;;
  foundit)   run_sync data_daemon~foundit-jobs-scraper '{"queries":["data analyst"],"locations":["Bangalore"],"postedWithinDays":7,"includeDescription":true,"maxJobsPerQuery":50}' ;;
  instahyre) run_sync data_daemon~instahyre-jobs-scraper '{"queries":["python"],"locations":["Bangalore"],"companySizes":["small","medium"],"includeDescription":true,"maxJobsPerQuery":50}' ;;
  luma)      run_sync data_daemon~luma-events-scraper '{"cities":["London"],"categories":["ai"],"daysAhead":30,"includeDetails":true,"maxEvents":50}' ;;

  # CSV with chosen columns (nested fields use dots; arrays become locations/0, locations/1, ...)
  csv)       run_sync data_daemon~iimjobs-jobs-scraper '{"queries":["investment banking"],"postedWithinDays":7,"includeDescription":false,"maxJobsPerQuery":100}' \
               '&format=csv&fields=title,company.name,locations,experienceMinYears,experienceMaxYears,applicants,postedAt,url' ;;
  async)
    RUN=$(curl -q -fsS -X POST "$API/acts/data_daemon~oracle-hcm-jobs-scraper/runs?maxTotalChargeUsd=$limit" \
      -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
      -d '{"careerSiteUrls":["https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/requisitions"],"postedWithinDays":7,"includeDetails":false,"maxJobsPerSite":0}') || lost
    RUN_ID=$(printf '%s' "$RUN" | python -c 'import json,sys; print(json.load(sys.stdin)["data"]["id"])' 2>/dev/null) || lost
    [[ $RUN_ID =~ ^[A-Za-z0-9]{17}$ ]] || lost
    echo "Run ID $RUN_ID. If interrupted, use bash curl.sh --read $RUN_ID" >&2
    exec python "$reader" --read "$RUN_ID" ;;
  *) usage ;;
esac
