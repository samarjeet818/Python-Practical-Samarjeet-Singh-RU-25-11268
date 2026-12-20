"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 4 - File Handling & Introduction to NumPy
Question Number: 4.2 - Structured Data ETL Pipeline (CSV to JSON & XML)
"""

import csv
import html
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "student_records.csv"
JSON_FILE = BASE_DIR / "cleaned_students.json"
XML_FILE = BASE_DIR / "cleaned_students.xml"
HTML_FILE = BASE_DIR / "student_report.html"

SAMPLE_RECORDS = [
    {"ID": 101, "Name": "Aarav", "Branch": "CSE", "Score": 91, "Status": "Active"},
    {"ID": 102, "Name": "Diya", "Branch": "CSE", "Score": 78, "Status": "Active"},
    {"ID": 103, "Name": "Kabir", "Branch": "ECE", "Score": 67, "Status": "Active"},
    {"ID": 104, "Name": "Meera", "Branch": "ECE", "Score": 88, "Status": "Active"},
    {"ID": 105, "Name": "Ishita", "Branch": "IT", "Score": 95, "Status": "Active"},
    {"ID": 106, "Name": "Dev", "Branch": "IT", "Score": 73, "Status": "Inactive"},
    {"ID": 107, "Name": "Anaya", "Branch": "CSE", "Score": 84, "Status": "Active"},
    {"ID": 108, "Name": "Rohan", "Branch": "ECE", "Score": 59, "Status": "Active"},
    {"ID": 109, "Name": "Sara", "Branch": "IT", "Score": 82, "Status": "Active"},
    {"ID": 110, "Name": "Vihaan", "Branch": "CSE", "Score": 69, "Status": "Inactive"},
    {"ID": 111, "Name": "Tara", "Branch": "ECE", "Score": 92, "Status": "Active"},
    {"ID": 112, "Name": "Arjun", "Branch": "IT", "Score": 76, "Status": "Active"},
]


def create_sample_csv(path=CSV_FILE):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["ID", "Name", "Branch", "Score", "Status"])
        writer.writeheader()
        writer.writerows(SAMPLE_RECORDS)


def read_csv(path=CSV_FILE):
    with open(path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def compute_group_statistics(records):
    groups = defaultdict(list)
    for record in records:
        groups[record["Branch"]].append(float(record["Score"]))
    summary = {}
    for branch, scores in sorted(groups.items()):
        summary[branch] = {
            "mean": round(statistics.mean(scores), 2),
            "min": min(scores),
            "max": max(scores),
            "count": len(scores),
        }
    return summary


def export_json(records, path=JSON_FILE):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def export_xml(records, path=XML_FILE):
    root = ET.Element("Students")
    for record in records:
        student = ET.SubElement(root, "Student")
        for key, value in record.items():
            ET.SubElement(student, key).text = str(value)
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export_html(records, path=HTML_FILE):
    headers = ["ID", "Name", "Branch", "Score", "Status"]
    rows = "\n".join(
        "<tr>" + "".join(f"<td>{html.escape(str(record[key]))}</td>" for key in headers) + "</tr>"
        for record in records
    )
    table_headers = "".join(f"<th>{header}</th>" for header in headers)
    document = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Student ETL Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 32px; background: #f4f7fb; color: #1f2937; }}
h1 {{ color: #17365d; }} table {{ border-collapse: collapse; width: 100%; background: white; }}
th, td {{ border: 1px solid #d4dbe5; padding: 10px; text-align: left; }}
th {{ background: #17365d; color: white; }} tr:nth-child(even) {{ background: #edf2f8; }}
</style></head><body><h1>Cleaned Student Records</h1>
<p>Records meeting the score threshold are shown below.</p>
<table><thead><tr>{table_headers}</tr></thead><tbody>{rows}</tbody></table>
</body></html>"""
    with open(path, "w", encoding="utf-8") as file:
        file.write(document)


def main():
    threshold_raw = input("Enter minimum score threshold (default 70): ").strip()
    threshold = float(threshold_raw) if threshold_raw else 70.0
    create_sample_csv()
    records = read_csv()
    summary = compute_group_statistics(records)
    filtered = [
        {**record, "ID": int(record["ID"]), "Score": float(record["Score"])}
        for record in records if float(record["Score"]) >= threshold
    ]
    export_json(filtered)
    export_xml(filtered)
    export_html(filtered)

    print("\nGroup statistics by branch:")
    for branch, stats in summary.items():
        print(f"{branch}: mean={stats['mean']}, min={stats['min']}, max={stats['max']}, count={stats['count']}")
    print(f"\nThreshold: {threshold}; records exported: {len(filtered)} of {len(records)}")
    print("Created:", CSV_FILE.name, JSON_FILE.name, XML_FILE.name, HTML_FILE.name)


if __name__ == "__main__":
    main()
