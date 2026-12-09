
import csv
from pathlib import Path
from collections import Counter
from statistics import mean, median

# Dataset location
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "data.csv"

# Load dataset using Python CSV module
with open(DATASET_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    columns = reader.fieldnames
    rows = list(reader)

print("\n========== DROPOUTSHIELD AI ==========")
print("Dataset loaded successfully!")

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Total Rows:", len(rows))
print("Total Columns:", len(columns))

# 2. Column names
print("\n2. COLUMN NAMES")
for column in columns:
    print(column)

# 3. First five records
print("\n3. FIRST FIVE RECORDS")
for row in rows[:5]:
    print(row)

# 4. Missing values
print("\n4. MISSING VALUES")
for column in columns:
    missing = sum(
        1 for row in rows
        if row[column] is None or row[column].strip() == ""
    )
    print(f"{column}: {missing}")

# 5. Duplicate records
print("\n5. DUPLICATE RECORDS")
unique_rows = set(
    tuple(row[column] for column in columns)
    for row in rows
)
print("Duplicate records:", len(rows) - len(unique_rows))

# 6. Student outcome distribution
print("\n6. STUDENT OUTCOME DISTRIBUTION")
target_column = "Target"

if target_column in columns:
    outcomes = Counter(row[target_column] for row in rows)
    for outcome, count in outcomes.items():
        percentage = count / len(rows) * 100
        print(f"{outcome}: {count} ({percentage:.2f}%)")
else:
    print("Target column not found!")

# 7. Numeric column summary
print("\n7. NUMERIC COLUMN SUMMARY")

for column in columns:
    values = []

    for row in rows:
        try:
            values.append(float(row[column]))
        except (ValueError, TypeError):
            continue

    if values and len(values) == len(rows):
        print(f"\n{column}")
        print("Mean:", round(mean(values), 2))
        print("Median:", round(median(values), 2))
        print("Minimum:", min(values))
        print("Maximum:", max(values))

print("\n========== ANALYSIS COMPLETED ==========")
