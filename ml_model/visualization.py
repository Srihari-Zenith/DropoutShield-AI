
import csv
from pathlib import Path
from collections import Counter, defaultdict

import matplotlib.pyplot as plt

# Dataset path
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "data.csv"

# Output folder
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
with open(DATASET_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    rows = list(reader)

print("Dataset loaded successfully!")
print("Total student records:", len(rows))

# ---------------------------------
# 1. Student Outcome Distribution
# ---------------------------------

outcomes = Counter(row["Target"] for row in rows)

plt.figure(figsize=(9, 5))
plt.bar(outcomes.keys(), outcomes.values())

plt.title("Student Outcome Distribution")
plt.xlabel("Student Outcome")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "outcome_distribution.png")
plt.show()

# ---------------------------------
# 2. Student Age Distribution
# ---------------------------------

ages = [
    int(row["Age at enrollment"])
    for row in rows
    if row["Age at enrollment"].strip()
]

plt.figure(figsize=(9, 5))
plt.hist(ages, bins=15, edgecolor="black")

plt.title("Student Age Distribution")
plt.xlabel("Age at Enrollment")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "age_distribution.png")
plt.show()

# ---------------------------------
# 3. Average Academic Grade
#    by Student Outcome
# ---------------------------------

grade_column = "Curricular units 2nd sem (grade)"
grade_data = defaultdict(list)

for row in rows:
    try:
        grade = float(row[grade_column])
        grade_data[row["Target"]].append(grade)
    except (ValueError, KeyError):
        continue

average_grades = {
    outcome: sum(grades) / len(grades)
    for outcome, grades in grade_data.items()
    if grades
}

plt.figure(figsize=(9, 5))
plt.bar(average_grades.keys(), average_grades.values())

plt.title("Average Second Semester Grade by Outcome")
plt.xlabel("Student Outcome")
plt.ylabel("Average Grade")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "academic_performance.png")
plt.show()

# ---------------------------------
# 4. Display Outcome Statistics
# ---------------------------------

print("\nSTUDENT OUTCOME STATISTICS")

for outcome, count in outcomes.items():
    percentage = count / len(rows) * 100
    print(f"{outcome}: {count} ({percentage:.2f}%)")

print("\nAVERAGE SECOND SEMESTER GRADES")

for outcome, grade in average_grades.items():
    print(f"{outcome}: {grade:.2f}")

print("\nAll visualizations generated successfully!")
print("Charts saved inside:", OUTPUT_DIR)
