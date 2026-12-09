
import csv
import numpy as np
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Load dataset
with open(DATASET_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    rows = list(reader)
    columns = reader.fieldnames

print("Dataset loaded:", len(rows), "records")

# 2. Separate features and target
target_column = "Target"
feature_names = [col for col in columns if col != target_column]

X = []
y = []

for row in rows:
    if not row[target_column].strip():
        continue

    features = []

    for column in feature_names:
        value = row[column].strip()

        try:
            features.append(float(value) if value else np.nan)
        except ValueError:
            raise ValueError(f"Invalid value in {column}: {value}")

    X.append(features)
    y.append(row[target_column].strip())

X = np.array(X, dtype=float)
y = np.array(y)

print("Feature shape:", X.shape)
print("Target shape:", y.shape)

# 3. Encode target labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

print("\nTarget encoding:")
for index, label in enumerate(label_encoder.classes_):
    print(label, "=", index)

# 4. Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# 5. Handle missing values using NumPy
median_values = np.nanmedian(X_train, axis=0)

if np.isnan(median_values).any():
    raise ValueError("A feature contains only missing values.")

train_missing = np.where(np.isnan(X_train))
X_train[train_missing] = median_values[train_missing[1]]

test_missing = np.where(np.isnan(X_test))
X_test[test_missing] = median_values[test_missing[1]]

print("\nMissing values handled using NumPy.")

# 6. Feature scaling
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("Feature scaling completed.")

# 7. Save processed dataset
np.savez_compressed(
    OUTPUT_DIR / "processed_data.npz",
    X_train=X_train,
    X_test=X_test,
    y_train=y_train,
    y_test=y_test,
    feature_names=np.array(feature_names),
    target_classes=label_encoder.classes_
)

# 8. Save preprocessing artifacts
joblib.dump(
    {
        "median_values": median_values,
        "scaler": scaler,
        "label_encoder": label_encoder,
        "feature_names": feature_names
    },
    OUTPUT_DIR / "preprocessing_artifacts.joblib"
)

print("\n========== PREPROCESSING COMPLETED ==========")
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)
print("Processed files saved successfully!")
