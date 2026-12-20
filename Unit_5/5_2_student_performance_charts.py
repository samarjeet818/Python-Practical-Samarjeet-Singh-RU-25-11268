"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.2 - Multi-Chart Student Performance Report
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "student_performance.csv"
BAR_FILE = BASE_DIR / "subject_average_bar.png"
PIE_FILE = BASE_DIR / "grade_distribution_pie.png"
HIST_FILE = BASE_DIR / "overall_percentage_histogram.png"
SUBJECTS = ["Mathematics", "Python", "Physics", "English", "Data Structures"]


def create_student_data():
    rng = np.random.default_rng(42)
    records = []
    for index in range(1, 26):
        section = "Section A" if index <= 12 else "Section B"
        marks = rng.integers(48, 100, size=len(SUBJECTS))
        record = {"Roll_No": f"STU{index:03d}", "Name": f"Student_{index:02d}", "Section": section}
        record.update({subject: int(mark) for subject, mark in zip(SUBJECTS, marks)})
        records.append(record)
    frame = pd.DataFrame(records)
    frame.to_csv(DATA_FILE, index=False)
    return frame


def add_performance_metrics(frame):
    result = frame.copy()
    result["Total"] = result[SUBJECTS].sum(axis=1)
    result["Percentage"] = result["Total"] / len(SUBJECTS)

    def assign_grade(percentage):
        if percentage >= 90:
            return "A"
        if percentage >= 80:
            return "B"
        if percentage >= 70:
            return "C"
        if percentage >= 60:
            return "D"
        return "F"

    result["Grade"] = result["Percentage"].apply(assign_grade)
    return result


def create_bar_chart(frame):
    averages_by_section = frame.groupby("Section")[SUBJECTS].mean()
    positions = np.arange(len(SUBJECTS))
    width = 0.36
    fig, ax = plt.subplots(figsize=(11, 6))
    for index, section in enumerate(averages_by_section.index):
        values = averages_by_section.loc[section].values
        bars = ax.bar(positions + (index - 0.5) * width, values, width, label=section)
        ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=8)
    ax.set_title("Average Subject Marks by Section", fontsize=15, weight="bold")
    ax.set_xlabel("Subjects")
    ax.set_ylabel("Average Marks (out of 100)")
    ax.set_xticks(positions, SUBJECTS, rotation=15, ha="right")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.45)
    ax.legend(title="Student Group")
    fig.tight_layout()
    fig.savefig(BAR_FILE, dpi=300, bbox_inches="tight")
    plt.close(fig)


def create_pie_chart(frame):
    grade_counts = frame["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
    labels = [grade for grade, count in grade_counts.items() if count > 0]
    values = [count for count in grade_counts.values if count > 0]
    largest_index = int(np.argmax(values))
    explode = [0.10 if index == largest_index else 0 for index in range(len(values))]

    fig, ax = plt.subplots(figsize=(8, 7))
    wedges, _, _ = ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        explode=explode,
        shadow=False,
        pctdistance=0.75,
    )
    ax.set_title("Student Grade Distribution", fontsize=15, weight="bold")
    ax.legend(wedges, [f"Grade {label}: {value}" for label, value in zip(labels, values)], title="Grades", loc="best")
    ax.axis("equal")
    fig.tight_layout()
    fig.savefig(PIE_FILE, dpi=300, bbox_inches="tight")
    plt.close(fig)


def create_histogram(frame):
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.hist(frame["Percentage"], bins=8, edgecolor="black", alpha=0.8, label="Students")
    ax.set_title("Distribution of Overall Student Percentages", fontsize=15, weight="bold")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.45)
    ax.legend()
    fig.tight_layout()
    fig.savefig(HIST_FILE, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    raw = create_student_data()
    report = add_performance_metrics(raw)
    averages = report[SUBJECTS].mean().round(2)
    grade_distribution = report["Grade"].value_counts().sort_index()

    create_bar_chart(report)
    create_pie_chart(report)
    create_histogram(report)
    report.to_csv(DATA_FILE, index=False)

    print("Student count:", len(report))
    print("Subject averages:\n", averages)
    print("Grade distribution:\n", grade_distribution)
    print("\nTop performer:")
    print(report.loc[report["Percentage"].idxmax(), ["Roll_No", "Name", "Total", "Percentage", "Grade"]])
    print("\nSaved dataset and charts:")
    for path in (DATA_FILE, BAR_FILE, PIE_FILE, HIST_FILE):
        print("-", path.name)


if __name__ == "__main__":
    main()
