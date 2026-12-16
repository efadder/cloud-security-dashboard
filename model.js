const records = [
  {
    "id": "F-01",
    "service": "Identity",
    "severity": "Critical",
    "team": "IAM",
    "title": "Standing directory privilege",
    "age": 29,
    "evidence": "No expiry recorded on the assignment.",
    "action": "Review role need and activation policy.",
    "status": "Open"
  },
  {
    "id": "F-02",
    "service": "Storage",
    "severity": "High",
    "team": "Data",
    "title": "Blob access permission",
    "age": 14,
    "evidence": "Account allows anonymous container configuration.",
    "action": "Check container access and consumer requirements.",
    "status": "Open"
  },
  {
    "id": "F-03",
    "service": "Key Vault",
    "severity": "High",
    "team": "Platform",
    "title": "Recovery gap",
    "age": 22,
    "evidence": "Purge protection setting is off.",
    "action": "Confirm retention and recovery owners.",
    "status": "Open"
  },
  {
    "id": "F-04",
    "service": "App Service",
    "severity": "Medium",
    "team": "Platform",
    "title": "Transport setting",
    "age": 6,
    "evidence": "HTTPS-only setting is false.",
    "action": "Test client redirects in staging.",
    "status": "Open"
  },
  {
    "id": "F-05",
    "service": "Identity",
    "severity": "High",
    "team": "IAM",
    "title": "Registration gap",
    "age": 42,
    "evidence": "Strong method registration missing.",
    "action": "Confirm user type and enrollment path.",
    "status": "Open"
  },
  {
    "id": "F-06",
    "service": "Storage",
    "severity": "Medium",
    "team": "Data",
    "title": "Restore drill overdue",
    "age": 17,
    "evidence": "No evidence from the current quarter.",
    "action": "Schedule a recovery test.",
    "status": "Open"
  },
  {
    "id": "F-07",
    "service": "Identity",
    "severity": "Medium",
    "team": "IAM",
    "title": "Unreviewed exception",
    "age": 11,
    "evidence": "One exception lacks an owner.",
    "action": "Assign a reviewer and expiry.",
    "status": "Open"
  },
  {
    "id": "F-08",
    "service": "App Service",
    "severity": "Critical",
    "team": "Platform",
    "title": "Unapproved release",
    "age": 8,
    "evidence": "Production revision lacks a recorded approval.",
    "action": "Reconcile the deployment with change records.",
    "status": "Open"
  },
  {
    "id": "F-09",
    "service": "Key Vault",
    "severity": "Low",
    "team": "Data",
    "title": "Missing service tag",
    "age": 3,
    "evidence": "Owner tag is blank.",
    "action": "Update the resource inventory.",
    "status": "Open"
  },
  {
    "id": "F-10",
    "service": "Storage",
    "severity": "High",
    "team": "Data",
    "title": "Legacy transport",
    "age": 7,
    "evidence": "TLS setting retested.",
    "action": "Keep the test result with the change.",
    "status": "Closed"
  },
  {
    "id": "F-11",
    "service": "Identity",
    "severity": "Medium",
    "team": "IAM",
    "title": "Stale eligibility",
    "age": 9,
    "evidence": "Role removal verified.",
    "action": "Review again next quarter.",
    "status": "Closed"
  },
  {
    "id": "F-12",
    "service": "Key Vault",
    "severity": "Low",
    "team": "Platform",
    "title": "Ownership record",
    "age": 5,
    "evidence": "Service contact confirmed.",
    "action": "Archive the attestation.",
    "status": "Closed"
  }
];

function select(rows, filters) {
  return rows.filter(row => Object.entries(filters).every(([key, value]) =>
    !value || row[key] === value));
}

function summary(rows) {
  const ages = rows.filter(r => r.status === "Open").map(r => r.age);
  return [rows.length, rows.filter(r => ["Critical","High"].includes(r.severity)).length,
          ages.length ? Math.max(...ages) + "d" : "—"];
}

if (typeof module !== "undefined") module.exports = { records, select, summary };
