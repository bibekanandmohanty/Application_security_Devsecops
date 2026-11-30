# Architecture
Developer -> GitHub -> TruffleHog -> SonarQube(SAST) -> Snyk SCA + Syft SBOM -> Build/Test -> Docker build -> Snyk Container -> Checkov -> ZAP baseline (ephemeral local container) -> JIRA (python, dedup by fingerprint label) -> fix -> rescan.
Gates: critical blocks; high via BLOCK_SEVERITY; medium/low reported. Tools skip cleanly when tokens are absent.
Baselines/false positives: suppress with .snyk ignore (expiry + reason), checkov:skip comments, ZAP rules file; record in JIRA with approver.
New-vs-existing: PR scans compare against main; only block on findings introduced by the diff.
