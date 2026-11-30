#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
docker build -t devsecops-app:local application
snyk container test devsecops-app:local --file=application/Dockerfile --severity-threshold=high --json-file-output=reports/snyk-container.json
