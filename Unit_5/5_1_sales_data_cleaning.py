"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation
"""

from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sales_transactions_raw.csv"
CLEAN_FILE = BASE_DIR / "sales_transactions_cleaned.csv"
SUMMARY_FILE = BASE_DIR / "sales_analysis_summary.txt"


def create_sample_data():
    rows = [
        ["O1001", "2026-11-01", "North", "Electronics", "Headphones", 2, 1800],
        ["O1002", "2026-11-02", "South", "Stationery", "Notebook", 10, 60],
        ["O1003", "2026-11-03", "East", "Electronics", "Keyboard", 3, 1200],
        ["O1004", "2026-11-04", "West", "Furniture", "Chair", 1, 4500],
        ["O1005", "2026-11-05", "North", "Stationery", "Pen Set", np.nan, 150],
        ["O1006", "2026-11-06", "South", "Electronics", "Mouse", 4, np.nan],
        ["O1007", "2026-11-07", "East", "Furniture", "Desk", 1, 8500],
        ["O1008", "2026-11-08", "West", "Stationery", "Folder", 8, 45],
        ["O1009", "2026-11-09", "North", "Electronics", "Monitor", 2, 9200],
        ["O1010", "2026-11-10", "South", "Furniture", "Lamp", 3, 900],
        ["O1011", "2026-11-11", "East", "Stationery", "Notebook", 12, 60],
        ["O1012", "2026-11-12", "West", "Electronics", "Webcam", 2, 2400],
        ["O1013", "2026-11-13", "North", "Furniture", "Shelf", 1, 5200],
        ["O1014", "2026-11-14", "South", "Stationery", "Pen Set", 5, 150],
        ["O1015", "2026-11-15", "East", "Electronics", "Headphones", 1, 1800],
        ["O1016", "2026-11-16", "West", "Furniture", "Chair", 2, 4500],
        ["O1017", "2026-11-17", np.nan, "Stationery", "Marker", 6, 80],
        ["O1018", "2026-11-18", "North", np.nan, "USB Cable", 7, 250],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    frame = pd.DataFrame(rows, columns=columns)
    frame = pd.concat([frame, frame.iloc[[1, 8]]], ignore_index=True)
    frame.to_csv(INPUT_FILE, index=False)
    return frame


def clean_and_analyze(frame):
    original_count = len(frame)
    cleaned = frame.drop_duplicates().copy()
    duplicate_count = original_count - len(cleaned)

    for column in ["Units_Sold", "Unit_Price"]:
        cleaned[column] = cleaned[column].fillna(cleaned[column].median())
    for column in ["Region", "Category", "Product"]:
        mode_values = cleaned[column].mode(dropna=True)
        fill_value = mode_values.iloc[0] if not mode_values.empty else "Unknown"
        cleaned[column] = cleaned[column].fillna(fill_value)

    cleaned["Date"] = pd.to_datetime(cleaned["Date"], errors="coerce")
    units_series = cleaned["Units_Sold"]
    price_series = cleaned["Unit_Price"]
    cleaned["Total_Sales"] = units_series.mul(price_series).round(2)

    region_summary = cleaned.groupby("Region").agg(
        total_sales=("Total_Sales", "sum"),
        average_sale=("Total_Sales", "mean"),
        transaction_count=("Order_ID", "count"),
    ).round(2)
    category_summary = cleaned.groupby("Category").agg(
        total_sales=("Total_Sales", "sum"),
        average_sale=("Total_Sales", "mean"),
        transaction_count=("Order_ID", "count"),
    ).round(2)

    high_value_sales = cleaned.loc[cleaned["Total_Sales"] >= 5000]
    first_five = cleaned.iloc[:5]
    descriptive_stats = cleaned[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2)
    return cleaned, duplicate_count, region_summary, category_summary, high_value_sales, first_five, descriptive_stats


def main():
    raw = create_sample_data()
    results = clean_and_analyze(raw)
    cleaned, duplicate_count, region_summary, category_summary, high_value, first_five, describe = results
    cleaned.to_csv(CLEAN_FILE, index=False, date_format="%Y-%m-%d")

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        file.write("SALES DATA CLEANING AND AGGREGATION REPORT\n")
        file.write("=" * 48 + "\n")
        file.write(f"Original rows: {len(raw)}\n")
        file.write(f"Duplicate rows removed: {duplicate_count}\n")
        file.write(f"Cleaned rows: {len(cleaned)}\n\n")
        file.write("Region summary:\n" + region_summary.to_string() + "\n\n")
        file.write("Category summary:\n" + category_summary.to_string() + "\n\n")
        file.write("describe():\n" + describe.to_string() + "\n\n")
        file.write("High-value sales (loc, Total_Sales >= 5000):\n" + high_value.to_string(index=False) + "\n\n")
        file.write("First five rows (iloc):\n" + first_five.to_string(index=False) + "\n")

    print(f"Original rows: {len(raw)} | Duplicates removed: {duplicate_count} | Cleaned rows: {len(cleaned)}")
    print("\nRegion summary:\n", region_summary)
    print("\nCategory summary:\n", category_summary)
    print("\ndescribe():\n", describe)
    print("\nSaved:", INPUT_FILE.name, CLEAN_FILE.name, SUMMARY_FILE.name)


if __name__ == "__main__":
    main()
