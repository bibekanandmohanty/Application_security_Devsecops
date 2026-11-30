#!/usr/bin/env python3
"""Parse scanner reports and create de-duplicated JIRA issues. Dry-run by default.
Env: JIRA_URL, JIRA_USER, JIRA_API_TOKEN (never hardcode). Pass --create to create issues."""
import argparse, hashlib, json, os, sys

SEV_ORDER = {"low": 1, "medium": 2, "high": 3, "critical": 4}

def norm(s):
    s = (s or "").lower()
    return "critical" if s == "critical" else "high" if s == "high" else "medium" if s in ("medium", "moderate") else "low"

def parse_snyk(path):
    d = json.load(open(path))
    for v in d.get("vulnerabilities", []):
        yield {"tool": "snyk", "id": v.get("id"), "title": v.get("title"), "severity": norm(v.get("severity")),
               "target": f'{v.get("packageName")}@{v.get("version")}',
               "fix": "Upgrade to " + ", ".join(v.get("fixedIn") or ["(no fix available)"])}

def parse_checkov(path):
    d = json.load(open(path))
    for r in (d if isinstance(d, list) else [d]):
        for c in r.get("results", {}).get("failed_checks", []):
            yield {"tool": "checkov", "id": c["check_id"], "title": c["check_name"],
                   "severity": norm(c.get("severity") or "medium"),
                   "target": f'{c["file_path"]}:{c["resource"]}', "fix": c.get("guideline") or "See Checkov guideline"}

def parse_zap(path):
    d = json.load(open(path))
    risk = {"3": "high", "2": "medium", "1": "low", "0": "low"}
    for s in d.get("site", []):
        for a in s.get("alerts", []):
            yield {"tool": "zap", "id": a.get("pluginid"), "title": a.get("name"),
                   "severity": risk.get(str(a.get("riskcode")), "low"), "target": s.get("@name", ""),
                   "fix": (a.get("solution") or "").replace("<p>", "").replace("</p>", "")[:500]}

PARSERS = {"snyk": parse_snyk, "checkov": parse_checkov, "zap": parse_zap}

def fingerprint(f):
    return hashlib.sha256(f'{f["tool"]}|{f["id"]}|{f["target"]}'.encode()).hexdigest()[:16]

def owner_for(f, cfg):
    for rule in cfg.get("ownership", []):
        if rule["match"] in f["target"]:
            return rule["assignee"]
    return cfg.get("default_assignee")

def load_findings(reports, threshold):
    out = []
    for spec in reports:
        tool, path = spec.split("=", 1)
        out += [f for f in PARSERS[tool](path) if SEV_ORDER[f["severity"]] >= SEV_ORDER[threshold]]
    return out

def jira(method, path, **kw):
    import requests
    r = requests.request(method, os.environ["JIRA_URL"].rstrip("/") + path,
                         auth=(os.environ["JIRA_USER"], os.environ["JIRA_API_TOKEN"]), timeout=30, **kw)
    r.raise_for_status()
    return r.json()

def exists(project, fp):
    # Open ticket with same fingerprint label => duplicate. Closed ticket + finding present => regression, new ticket.
    jql = f'project = "{project}" AND labels = "sec-{fp}" AND statusCategory != Done'
    return jira("GET", "/rest/api/2/search", params={"jql": jql, "maxResults": 1})["total"] > 0

def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--report", action="append", required=True, help="tool=path (snyk|checkov|zap)")
    p.add_argument("--config", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.example.json"))
    p.add_argument("--threshold", default="high", choices=list(SEV_ORDER))
    p.add_argument("--run-url", default=os.environ.get("RUN_URL", ""))
    p.add_argument("--create", action="store_true")
    a = p.parse_args(argv)
    cfg = json.load(open(a.config))
    findings = load_findings(a.report, a.threshold)
    created = 0
    for f in findings:
        fp = fingerprint(f)
        desc = (f'Tool: {f["tool"]}\nSeverity: {f["severity"]}\nAffected: {f["target"]}\n'
                f'Finding ID: {f["id"]}\nRemediation: {f["fix"]}\nReport: {a.run_url}')
        summary = f'[{f["severity"].upper()}] {f["title"]} - {f["target"]}'[:250]
        if not a.create:
            print("DRY-RUN", fp, summary); continue
        if exists(cfg["project"], fp):
            print("SKIP duplicate", fp); continue
        fields = {"project": {"key": cfg["project"]}, "issuetype": {"name": cfg.get("issue_type", "Bug")},
                  "summary": summary, "description": desc, "labels": ["security", f"sec-{fp}", f["tool"]]}
        who = owner_for(f, cfg)
        if who:
            fields["assignee"] = {"accountId": who}
        print("CREATED", jira("POST", "/rest/api/2/issue", json={"fields": fields})["key"]); created += 1
    print(f"{len(findings)} findings >= {a.threshold}; {created} created")
    return 0

if __name__ == "__main__":
    sys.exit(main())
