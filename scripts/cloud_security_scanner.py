import subprocess
import json
from datetime import datetime, timezone
from collections import Counter

PROJECT = "kkgcplabs01-047"
results = []

def scan(resource, command, checks):
    try:
        data = json.loads(subprocess.check_output(
            ["gcloud"] + command +
            ["--project=" + PROJECT, "--format=json"],
            text=True, stderr=subprocess.PIPE
        ))
    except Exception as error:
        for name, condition in checks:
            results.append({
                "resource": resource,
                "check": name,
                "status": "UNKNOWN"
            })
        return

    for name, condition in checks:
        try:
            status = "PASS" if condition(data) else "FAIL"
        except Exception:
            status = "UNKNOWN"

        results.append({
            "resource": resource,
            "check": name,
            "status": status
        })

scan("security-vm",
    ["compute", "instances", "describe",
     "security-vm", "--zone=us-central1-a"],
    [
        ("Secure Boot", lambda d:
         d["shieldedInstanceConfig"]["enableSecureBoot"]),
        ("vTPM", lambda d:
         d["shieldedInstanceConfig"]["enableVtpm"]),
        ("Integrity Monitoring", lambda d:
         d["shieldedInstanceConfig"]["enableIntegrityMonitoring"]),
        ("No Public IP", lambda d:
         all(not n.get("accessConfigs")
             for n in d["networkInterfaces"])),
        ("Block Project SSH Keys", lambda d:
         any(i["key"] == "block-project-ssh-keys"
             and i["value"].lower() == "true"
             for i in d.get("metadata", {}).get("items", [])))
    ])

scan("security-subnet",
    ["compute", "networks", "subnets", "describe",
     "security-subnet", "--region=us-central1"],
    [
        ("VPC Flow Logs", lambda d:
         d.get("logConfig", {}).get("enable", False)),
        ("Private Google Access", lambda d:
         d.get("privateIpGoogleAccess", False)),
        ("Flow Sampling Policy", lambda d:
         d.get("logConfig", {}).get("enable", False)
         and 0 < d["logConfig"]["flowSampling"] < 0.3)
    ])

scan("security-allow-internal",
    ["compute", "firewall-rules", "describe",
     "security-allow-internal"],
    [
        ("Restricted Source Range", lambda d:
         d.get("sourceRanges") == ["10.10.0.0/24"]),
        ("Firewall Logging", lambda d:
         d.get("logConfig", {}).get("enable", False))
    ])

scan("security-reports",
    ["storage", "buckets", "describe",
     "gs://kkgcplabs01-047-security-reports"],
    [
        ("Public Access Prevention", lambda d:
         d["public_access_prevention"] == "enforced"),
        ("Uniform Bucket Access", lambda d:
         d["uniform_bucket_level_access"]),
        ("Object Versioning", lambda d:
         d["versioning_enabled"])
    ])

print("\nGCP AUTOMATED SECURITY ASSESSMENT")
print("=" * 65)

for result in results:
    print(f'{result["status"]:8} | '
          f'{result["resource"]:24} | '
          f'{result["check"]}')

counts = Counter(r["status"] for r in results)

print("=" * 65)
print("Total checks:", len(results))
for status in ["PASS", "FAIL", "UNKNOWN"]:
    print(f"{status}: {counts[status]}")

report = {
    "project": PROJECT,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "summary": dict(counts),
    "findings": results
}

with open("reports/live-security-scan.json", "w") as f:
    json.dump(report, f, indent=2)

print("\nJSON security report generated.")
