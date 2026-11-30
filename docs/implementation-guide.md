# Implementation guide
Run: cd application && npm install && npm test; ENABLE_INSECURE_DEMO=true npm start (loopback only).
Scans: see sca/snyk, container-security/scripts/scan.sh, iac/checkov, scripts/run-zap-baseline.sh.
Fortify on Demand (commercial): create app release, run scripts/package-for-fod.sh, upload zip, start static scan, triage Critical/High, record false positives with justification, export report to evidence/01-sast.
JIRA: export JIRA_URL, JIRA_USER, JIRA_API_TOKEN; copy config.example.json; dry run first, then --create.
