
import csv
import numpy as np
import joblib

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load trained model and preprocessing artifacts
MODEL_PATH = OUTPUT_DIR / "improved_best_model.joblib"
ARTIFACT_PATH = OUTPUT_DIR / "preprocessing_artifacts.joblib"

model = joblib.load(MODEL_PATH)
artifacts = joblib.load(ARTIFACT_PATH)

scaler = artifacts["scaler"]
label_encoder = artifacts["label_encoder"]
feature_names = artifacts["feature_names"]
median_values = artifacts["median_values"]


def predict_student(student_data):

    # Validate input features
    missing_features = [
        feature for feature in feature_names
        if feature not in student_data
    ]

    if missing_features:
        raise ValueError(
            f"Missing features: {missing_features}"
        )

    # Convert input into numerical format
    values = []

    for feature in feature_names:
        value = student_data[feature]

        if value is None or value == "":
            value = np.nan

        values.append(float(value))

    X = np.array(values, dtype=float).reshape(1, -1)

    # Handle missing values
    missing_positions = np.where(np.isnan(X))

    X[missing_positions] = median_values[
        missing_positions[1]
    ]

    # Apply same scaler used during training
    X_scaled = scaler.transform(X)

    # Predict student outcome
    prediction = model.predict(X_scaled)

    predicted_label = label_encoder.inverse_transform(
        prediction.astype(int)
    )[0]

    # Class probabilities
    probabilities = model.predict_proba(X_scaled)[0]

    probability_results = {
        label_encoder.classes_[i]: round(
            float(probabilities[i]), 4
        )
        for i in range(len(probabilities))
    }

    return {
        "predicted_outcome": str(predicted_label),
        "class_probabilities": probability_results
    }


# Test using an actual dataset record
if __name__ == "__main__":

    dataset_path = BASE_DIR / "dataset" / "data.csv"

    with open(
        dataset_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file, delimiter=";")
        sample = next(reader)

    student_input = {
        feature: sample[feature]
        for feature in feature_names
    }

    result = predict_student(student_input)

    print("\n========== STUDENT PREDICTION ==========")
    print("Predicted outcome:", result["predicted_outcome"])

    print("\nClass probabilities:")

    for label, probability in result["class_probabilities"].items():
        print(label, ":", probability)

    print("\nPrediction engine working successfully!")
