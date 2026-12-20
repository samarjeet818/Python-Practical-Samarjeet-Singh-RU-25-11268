"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 4 - File Handling & Introduction to NumPy
Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
"""

from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"


def generate_sample_log(path=LOG_FILE):
    """Create a repeatable sample server log with 24 timestamped entries."""
    messages = [
        ("INFO", "User login completed successfully"),
        ("INFO", "Database connection established"),
        ("WARNING", "Memory usage crossed warning threshold"),
        ("ERROR", "Payment service connection failed"),
        ("INFO", "Request processed successfully"),
        ("INFO", "User profile updated"),
        ("WARNING", "API response time is higher than expected"),
        ("ERROR", "Database query timed out"),
        ("INFO", "Backup job started"),
        ("INFO", "Backup job completed successfully"),
        ("WARNING", "Disk space is running low"),
        ("INFO", "New user registered"),
        ("ERROR", "Authentication token is invalid"),
        ("INFO", "Cache refreshed successfully"),
        ("INFO", "Request processed successfully"),
        ("WARNING", "High CPU usage detected"),
        ("ERROR", "Email service failed to send message"),
        ("INFO", "Scheduled report generated"),
        ("INFO", "Database connection established"),
        ("WARNING", "Retry limit nearly reached"),
        ("ERROR", "File upload failed validation"),
        ("INFO", "User logout completed"),
        ("INFO", "Health check passed successfully"),
        ("ERROR", "Payment service connection failed"),
    ]
    start = datetime(2026, 12, 20, 9, 0, 0)
    with open(path, "w", encoding="utf-8") as file:
        for index, (severity, message) in enumerate(messages):
            timestamp = (start + timedelta(minutes=index * 3)).strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{timestamp} {severity} {message}\n")


def analyze_log(path=LOG_FILE):
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
    lines = content.splitlines()
    severity_counts = Counter()
    message_words = Counter()
    for line in lines:
        match = re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} (INFO|WARNING|ERROR) (.*)$", line)
        if match:
            severity_counts[match.group(1)] += 1
            message_words.update(word.lower() for word in re.findall(r"[A-Za-z']+", match.group(2)))
    all_words = re.findall(r"\b\w+\b", content)
    return {
        "total_lines": len(lines),
        "total_words": len(all_words),
        "total_characters": len(content),
        "severity_counts": severity_counts,
        "top_words": message_words.most_common(5),
    }


def write_report(report, path=REPORT_FILE):
    with open(path, "w", encoding="utf-8") as file:
        file.write("SERVER LOG ANALYSIS REPORT\n")
        file.write("=" * 34 + "\n")
        file.write(f"Total lines: {report['total_lines']}\n")
        file.write(f"Total words: {report['total_words']}\n")
        file.write(f"Total characters: {report['total_characters']}\n\n")
        file.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            file.write(f"  {level}: {report['severity_counts'].get(level, 0)}\n")
        file.write("\nTop 5 words in log messages:\n")
        for word, count in report["top_words"]:
            file.write(f"  {word}: {count}\n")


def append_audit(path=AUDIT_FILE):
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")


def main():
    generate_sample_log()
    report = analyze_log()
    write_report(report)
    append_audit()
    print("Log analysis completed.")
    print(f"Log file: {LOG_FILE.name}")
    print(f"Report file: {REPORT_FILE.name}")
    print(f"Audit file: {AUDIT_FILE.name}")
    print(f"Lines: {report['total_lines']} | Words: {report['total_words']} | Characters: {report['total_characters']}")
    print("Severity counts:", dict(report["severity_counts"]))
    print("Top words:", report["top_words"])


if __name__ == "__main__":
    main()
