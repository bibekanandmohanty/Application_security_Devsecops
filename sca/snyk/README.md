Requires SNYK_TOKEN (free tier has monthly test limits).
  snyk auth $SNYK_TOKEN
  snyk test --file=application/package.json --severity-threshold=high --json-file-output=reports/snyk-sca.json
  snyk sbom --format=cyclonedx1.5+json --file=application/package.json > reports/sbom-snyk.cdx.json
Open-source alternative: syft (scripts/generate-sbom.sh) + grype.
