import json
from collections import Counter

controls = {
    "Secure Boot": ("A.8.9", "PR.PS-01"),
    "vTPM": ("A.8.24", "PR.DS-01"),
    "Integrity Monitoring": ("A.8.16", "DE.CM-09"),
    "No Public IP": ("A.8.20", "PR.IR-01"),
    "Block Project SSH Keys": ("A.8.2", "PR.AA-05"),
    "VPC Flow Logs": ("A.8.15", "DE.CM-01"),
    "Private Google Access": ("A.8.20", "PR.IR-01"),
    "Flow Sampling Policy": ("A.8.16", "DE.CM-01"),
    "Restricted Source Range": ("A.8.20", "PR.IR-01"),
    "Firewall Logging": ("A.8.15", "DE.CM-01"),
    "Public Access Prevention": ("A.8.3", "PR.AA-05"),
    "Uniform Bucket Access": ("A.8.3", "PR.AA-05"),
    "Object Versioning": ("A.8.13", "PR.DS-11")
}

with open("reports/live-security-scan.json") as f:
    report = json.load(f)

findings = []

print("AUTOMATED COMPLIANCE ASSESSMENT")
print("=" * 75)
print(f'{"STATUS":8} {"SECURITY CONTROL":30} {"ISO 27001":12} NIST CSF')
print("=" * 75)

for item in report["findings"]:
    iso, nist = controls.get(
        item["check"], ("UNMAPPED", "UNMAPPED")
    )

    finding = {
        **item,
        "iso_27001_2022": iso,
        "nist_csf_2": nist
    }

    findings.append(finding)

    print(f'{item["status"]:8} '
          f'{item["check"]:30} '
          f'{iso:12} {nist}')

summary = Counter(f["status"] for f in findings)

output = {
    "project": report["project"],
    "assessment_timestamp": report["timestamp"],
    "frameworks": ["ISO 27001:2022", "NIST CSF 2.0"],
    "summary": dict(summary),
    "findings": findings,
    "outstanding_iac_findings": json.load(open("reports/failed-findings.json")),
    "assessment_limitations": [
        "Prowler has restricted assessment coverage",
        "Control mappings are indicative",
        "Passing checks do not establish full compliance"
    ]
}

with open("reports/compliance-report.json", "w") as f:
    json.dump(output, f, indent=2)

print("=" * 75)
print("Mapped checks:", len(findings))
print("Outstanding IaC findings:", len(output["outstanding_iac_findings"]))
print("Compliance report generated.")
