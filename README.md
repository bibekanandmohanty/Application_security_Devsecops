# DevSecOps Learning Repository
One reference Node.js app wired to an end-to-end DevSecOps pipeline (GitHub Actions; Jenkinsfile as secondary reference).
## Status honesty
Learned / Demonstrated / Implemented / Planned must be recorded in H1_H2_Evidence_Tracker.xlsx only with real evidence.
Written but NOT yet executed or validated by the author: pipeline run, Terraform validate, Snyk/ZAP/Checkov scans, JIRA integration against a live instance.
## Safety
Insecure code lives in application/src/insecure, loads only with ENABLE_INSECURE_DEMO=true and binds 127.0.0.1. Never deploy it. Terraform creates nothing unless enable_aws=true.
## Quick start
cd application && npm install && npm test
pip install -r jira-integration/requirements.txt pytest && pytest jira-integration/tests
python jira-integration/create_jira_issues.py --report snyk=jira-integration/tests/sample_snyk.json   # dry run
