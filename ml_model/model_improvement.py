
import numpy as np
import joblib
import json
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from imblearn.over_sampling import SMOTE


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. LOAD PROCESSED DATASET
# --------------------------------------------------

data = np.load(
    OUTPUT_DIR / "processed_data.npz",
    allow_pickle=True
)

X_train = data["X_train"]
X_test = data["X_test"]
y_train = data["y_train"]
y_test = data["y_test"]

target_classes = data["target_classes"]

class_labels = np.arange(len(target_classes))


# --------------------------------------------------
# 3. LOAD BASELINE RANDOM FOREST
# --------------------------------------------------

baseline = joblib.load(
    OUTPUT_DIR / "best_model.joblib"
)

baseline_predictions = baseline.predict(X_test)


# --------------------------------------------------
# 4. BALANCED RANDOM FOREST
# --------------------------------------------------

balanced_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=15,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

balanced_model.fit(X_train, y_train)

balanced_predictions = balanced_model.predict(X_test)


# --------------------------------------------------
# 5. SMOTE RANDOM FOREST
# --------------------------------------------------

smote = SMOTE(random_state=42)

X_resampled, y_resampled = smote.fit_resample(
    X_train,
    y_train
)

print("\nOriginal training distribution:")
print(np.bincount(y_train))

print("\nSMOTE training distribution:")
print(np.bincount(y_resampled))


smote_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=15,
    random_state=42,
    n_jobs=-1
)

smote_model.fit(X_resampled, y_resampled)

smote_predictions = smote_model.predict(X_test)


# --------------------------------------------------
# 6. MODEL COMPARISON
# --------------------------------------------------

models = {
    "Baseline Random Forest": (
        baseline,
        baseline_predictions
    ),
    "Balanced Random Forest": (
        balanced_model,
        balanced_predictions
    ),
    "SMOTE Random Forest": (
        smote_model,
        smote_predictions
    )
}

results = {}
detailed_reports = {}


for name, (model, predictions) in models.items():

    # Overall evaluation metrics
    results[name] = {
        "accuracy": float(
            accuracy_score(y_test, predictions)
        ),
        "precision": float(
            precision_score(
                y_test,
                predictions,
                average="weighted",
                zero_division=0
            )
        ),
        "recall": float(
            recall_score(
                y_test,
                predictions,
                average="weighted",
                zero_division=0
            )
        ),
        "f1_score": float(
            f1_score(
                y_test,
                predictions,
                average="weighted",
                zero_division=0
            )
        )
    }

    # Class-wise evaluation
    report = classification_report(
        y_test,
        predictions,
        labels=class_labels,
        target_names=[str(c) for c in target_classes],
        output_dict=True,
        zero_division=0
    )

    detailed_reports[name] = report

    print("\n========================================")
    print(name)
    print("========================================")

    print(
        classification_report(
            y_test,
            predictions,
            labels=class_labels,
            target_names=[str(c) for c in target_classes],
            zero_division=0
        )
    )


# --------------------------------------------------
# 7. SAVE MODEL COMPARISON RESULTS
# --------------------------------------------------

with open(
    OUTPUT_DIR / "improvement_results.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        results,
        file,
        indent=4
    )


# --------------------------------------------------
# 8. SAVE DETAILED CLASSIFICATION REPORTS
# --------------------------------------------------

with open(
    OUTPUT_DIR / "classification_reports.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        detailed_reports,
        file,
        indent=4
    )


# --------------------------------------------------
# 9. GENERATE CONFUSION MATRICES
# --------------------------------------------------

confusion_matrices = {}

for name, (model, predictions) in models.items():

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=class_labels
    )

    confusion_matrices[name] = cm.tolist()

    display = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=target_classes
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    display.plot(
        cmap="Blues",
        values_format="d",
        ax=ax,
        colorbar=True
    )

    plt.title(
        f"{name} - Confusion Matrix",
        fontsize=14,
        fontweight="bold"
    )

    plt.tight_layout()

    safe_name = name.lower().replace(" ", "_")

    matrix_path = (
        OUTPUT_DIR / f"{safe_name}_confusion_matrix.png"
    )

    plt.savefig(
        matrix_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("\nConfusion matrix saved:", matrix_path)


# --------------------------------------------------
# 10. SAVE CONFUSION MATRIX DATA
# --------------------------------------------------

with open(
    OUTPUT_DIR / "confusion_matrix_results.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        {
            "class_labels": [
                str(c) for c in target_classes
            ],
            "matrices": confusion_matrices
        },
        file,
        indent=4
    )


# --------------------------------------------------
# 11. SELECT BEST MODEL
# --------------------------------------------------

best_name = max(
    results,
    key=lambda name: results[name]["f1_score"]
)

best_model = models[best_name][0]
best_predictions = models[best_name][1]


# --------------------------------------------------
# 12. SAVE SELECTED IMPROVED MODEL
# --------------------------------------------------

joblib.dump(
    best_model,
    OUTPUT_DIR / "improved_best_model.joblib"
)


# --------------------------------------------------
# 13. SAVE FINAL MODEL EVALUATION
# --------------------------------------------------

final_report = {
    "selected_model": best_name,
    "overall_metrics": results[best_name],
    "class_wise_metrics": detailed_reports[best_name],
    "confusion_matrix": confusion_matrices[best_name],
    "class_labels": [
        str(c) for c in target_classes
    ]
}

with open(
    OUTPUT_DIR / "final_model_evaluation.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        final_report,
        file,
        indent=4
    )


# --------------------------------------------------
# 14. FINAL SUMMARY
# --------------------------------------------------

print("\n========================================")
print("FINAL MODEL EVALUATION SUMMARY")
print("========================================")

print("Selected model:", best_name)

print(
    "Accuracy:",
    round(results[best_name]["accuracy"] * 100, 2),
    "%"
)

print(
    "Weighted Precision:",
    round(results[best_name]["precision"] * 100, 2),
    "%"
)

print(
    "Weighted Recall:",
    round(results[best_name]["recall"] * 100, 2),
    "%"
)

print(
    "Weighted F1-score:",
    round(results[best_name]["f1_score"] * 100, 2),
    "%"
)

print("\nImproved model saved successfully!")
print("Model comparison saved successfully!")
print("Classification reports saved successfully!")
print("Confusion matrices saved successfully!")
print("Final evaluation report saved successfully!")

print("\nALL MODEL EVALUATIONS COMPLETED!")
