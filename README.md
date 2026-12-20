# Python Programming Practicals — Samarjeet Singh

**Roll Number:** `RU-25-11268`  
**Repository:** `Python-Practical-Samarjeet-Singh-RU-25-11268`

This repository contains 10 completed Python practical programs, with exactly two questions attempted from each unit, following the supplied *Python Programming Practical Assignment List & GitHub Submission Guidelines*.

## Questions attempted

| Unit | Question numbers | Topics |
|---|---|---|
| Unit 1 | 1.1, 1.2 | Number theory and patterns; text forensics and password policy |
| Unit 2 | 2.2, 2.3 | Recursive functions and functional data pipeline; scientific calculator and exception handling |
| Unit 3 | 3.1, 3.2 | Multi-account banking; employee payroll using inheritance and polymorphism |
| Unit 4 | 4.1, 4.2 | Log analyzer and report generator; CSV-to-JSON/XML/HTML ETL |
| Unit 5 | 5.1, 5.2 | Sales data cleaning and aggregation; student performance visualizations |

## Repository structure

```text
Python-Practical-Samarjeet-Singh-RU-25-11268/
├── README.md
├── requirements.txt
├── .gitignore
├── Unit_1/
│   ├── 1_1_number_theory_pattern_suite.py
│   └── 1_2_text_forensics_password_auditor.py
├── Unit_2/
│   ├── 2_2_functional_data_pipeline.py
│   └── 2_3_scientific_calculator_logger.py
├── Unit_3/
│   ├── 3_1_multi_account_banking.py
│   └── 3_2_employee_payroll.py
├── Unit_4/
│   ├── 4_1_log_analyzer.py
│   ├── server.log
│   ├── report.txt
│   ├── audit.txt
│   ├── 4_2_structured_data_etl.py
│   ├── student_records.csv
│   ├── cleaned_students.json
│   ├── cleaned_students.xml
│   └── student_report.html
└── Unit_5/
    ├── 5_1_sales_data_cleaning.py
    ├── sales_transactions_raw.csv
    ├── sales_transactions_cleaned.csv
    ├── sales_analysis_summary.txt
    ├── 5_2_student_performance_charts.py
    ├── student_performance.csv
    ├── subject_average_bar.png
    ├── grade_distribution_pie.png
    └── overall_percentage_histogram.png
```

## Setup

Python 3.10 or later is recommended.

```bash
python -m pip install -r requirements.txt
```

## Run the programs

Run each program from its unit folder or by providing its path from the repository root. For example:

```bash
python Unit_1/1_1_number_theory_pattern_suite.py
python Unit_1/1_2_text_forensics_password_auditor.py
python Unit_2/2_2_functional_data_pipeline.py
python Unit_2/2_3_scientific_calculator_logger.py
python Unit_3/3_1_multi_account_banking.py
python Unit_3/3_2_employee_payroll.py
python Unit_4/4_1_log_analyzer.py
python Unit_4/4_2_structured_data_etl.py
python Unit_5/5_1_sales_data_cleaning.py
python Unit_5/5_2_student_performance_charts.py
```

Unit 4 and Unit 5 scripts generate or refresh their supporting files in the same unit folder. The Unit 5 chart program saves PNG charts at 300 DPI.

## Notes

- The datasets are synthetic sample data created for demonstrating the requested Python concepts; they are not real student, customer, or business records.
- Currency values are illustrative and use the ₹ symbol in console reports.
- The password auditor evaluates the entered password locally and does not store it.
