import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import create_jira_issues as c
def test_parse_and_fingerprint():
    f = c.load_findings(["snyk=" + os.path.join(os.path.dirname(__file__), "sample_snyk.json")], "high")
    assert len(f) == 1 and f[0]["severity"] == "critical"
    assert c.fingerprint(f[0]) == c.fingerprint(dict(f[0]))
