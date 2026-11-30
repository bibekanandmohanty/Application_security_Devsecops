#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
zip -r reports/fod-source.zip application/src application/package.json -x '*/node_modules/*'
echo "Created reports/fod-source.zip"
