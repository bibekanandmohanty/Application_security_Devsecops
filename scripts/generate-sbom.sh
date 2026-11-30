#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
syft dir:application -o cyclonedx-json=reports/sbom.cdx.json -o spdx-json=reports/sbom.spdx.json
