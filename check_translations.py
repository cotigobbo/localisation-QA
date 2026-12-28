
import json
import csv
import re
from pathlib import Path
from collections import Counter


def find_issues(source, target):
    issues = []

    for key in source:
        if key not in target:
            issues.append({
                "key": key,
                "issue": "Missing key",
                "expected": source[key],
                "actual": ""
            })

        elif not isinstance(target[key], str):
                    issues.append({
                        "key": key,
                        "issue": "Invalid translation value",
                        "expected": source[key],
                        "actual": str(target[key])
            })

        elif not target[key].strip():
            issues.append({
                "key": key,
                "issue": "Empty translation",
                "expected": source[key],
                "actual": target[key]
            })

        else:
            source_placeholders = Counter(
                re.findall(r"\{[^{}]+\}", source[key])
            )

            target_placeholders = Counter(
                re.findall(r"\{[^{}]+\}", target[key])
            )

            if source_placeholders != target_placeholders:
                issues.append({
                    "key": key,
                    "issue": "Placeholder mismatch",
                    "expected": str(dict(source_placeholders)),
                    "actual": str(dict(target_placeholders))
                })



    for key in target:
        if key not in source:
            issues.append({
                "key": key,
                "issue": "Unexpected translation key",
                "expected": "",
                "actual": ""
        })
        
        
    return issues



def main():
    folder = Path(__file__).parent

    with open(folder / "en.json", encoding="utf-8") as file:
        source = json.load(file)

    with open(folder / "es.json", encoding="utf-8") as file:
        target = json.load(file)

    issues = find_issues(source, target)

    report_path = folder / "qa_report.csv"

    with open(report_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["key", "issue", "expected", "actual"]
        )
        writer.writeheader()
        writer.writerows(issues)

    print(f"Found {len(issues)} localisation issues.")
    print(f"Report saved to: {report_path}")


if __name__ == "__main__":
    main()
