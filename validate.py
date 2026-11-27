"""Clinical Trial Data Validation Tool — Project 1 for MS Clinical Research.

What it does (matches the job posting):
  - Data validation: finds missing values in trial data
  - Anomaly detection: flags out-of-range vitals and lab values
  - Duplicate detection: flags the same subject entered twice
  - Reporting assistance: writes a validation report (validation_report.json)

How to run (command line):
    python3 validate.py

How to use as an API:
    python3 app.py        (Flask API — see app.py and README.md)

No extra installs needed for the command-line version — it uses only
Python's built-in csv and json modules.
"""
import csv
import json

# Normal ranges for a healthy adult (simple rules for this demo)
RANGES = {
    "age": (18, 90),
    "systolic_bp": (90, 140),
    "diastolic_bp": (60, 90),
    "heart_rate": (40, 120),
    "lab_glucose": (70, 140),
}


def validate_rows(rows):
    """Validate a list of trial-data rows (dicts). Returns the report dict.
    Used by both the command-line tool and the Flask API (app.py)."""
    issues = []
    seen_subjects = set()

    for row in rows:
        sid = row.get("subject_id", "?")

        # 1. Missing values
        for column, value in row.items():
            if value == "" or value is None:
                issues.append({"subject": sid, "type": "missing_value",
                               "detail": f"{column} is empty"})

        # 2. Duplicate subject IDs
        if sid in seen_subjects:
            issues.append({"subject": sid, "type": "duplicate_subject",
                           "detail": f"subject {sid} appears more than once"})
        seen_subjects.add(sid)

        # 3. Out-of-range values (anomaly detection)
        for column, (low, high) in RANGES.items():
            value = row.get(column, "")
            if value == "" or value is None:
                continue
            number = float(value)
            if number < low or number > high:
                issues.append({"subject": sid, "type": "out_of_range",
                               "detail": f"{column} = {value} (normal range {low}-{high})"})

    return {
        "total_rows_checked": len(rows),
        "total_issues_found": len(issues),
        "issues": issues,
    }


def validate_csv_file(path):
    """Validate a CSV file on disk. Returns the report dict."""
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return validate_rows(rows)


def main():
    report = validate_csv_file("sample_data.csv")
    print(f"Checked {report['total_rows_checked']} rows.")
    print(f"Found {report['total_issues_found']} issues:\n")
    for issue in report["issues"]:
        print(f"  [{issue['type']}] {issue['subject']}: {issue['detail']}")

    with open("validation_report.json", "w") as f:
        json.dump(report, f, indent=2)
    print("\nFull report saved to validation_report.json")


if __name__ == "__main__":
    main()
