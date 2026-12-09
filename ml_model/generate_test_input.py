
import csv
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Required student outcomes
required_classes = ["Dropout", "Enrolled", "Graduate"]

# Store one actual student from each class
sample_students = {}

with open(
    DATASET_PATH,
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file, delimiter=";")

    for row in reader:

        target = row["Target"].strip()

        if target in required_classes and target not in sample_students:

            student_features = {
                key: float(value) if value.strip() else None
                for key, value in row.items()
                if key != "Target"
            }

            sample_students[target] = student_features

        if len(sample_students) == len(required_classes):
            break

# Generate individual test files
for outcome, features in sample_students.items():

    filename = f"test_{outcome.lower()}.json"
    output_path = OUTPUT_DIR / filename

    output_path.write_text(
        json.dumps({"features": features}, indent=4),
        encoding="utf-8"
    )

    print(f"{outcome} sample generated!")
    print("Features:", len(features))
    print("Saved:", output_path)

# Preserve existing frontend sample file
first_outcome = required_classes[0]

OUTPUT_PATH = OUTPUT_DIR / "test_student.json"

OUTPUT_PATH.write_text(
    json.dumps(
        {"features": sample_students[first_outcome]},
        indent=4
    ),
    encoding="utf-8"
)

print("\nAll three test samples generated successfully!")
