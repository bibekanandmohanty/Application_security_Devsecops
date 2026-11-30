#!/usr/bin/env bash
# Passive ZAP baseline against an ephemeral LOCAL container on a private docker network. Authorized targets only.
set -euo pipefail
cd "$(dirname "$0")/.."
docker build -t devsecops-app:local application
docker network create zapnet 2>/dev/null || true
docker run -d --rm --name app --network zapnet devsecops-app:local
sleep 5
mkdir -p reports && chmod 777 reports
docker run --rm --network zapnet -v "$PWD/reports:/zap/wrk" ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t http://app:3000 -J zap-report.json -r zap-report.html || true
docker stop app || true; docker network rm zapnet || true
