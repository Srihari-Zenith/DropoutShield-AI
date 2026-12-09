
import numpy as np
import joblib
import json
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from xgboost import XGBClassifier

# Project paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

DATA_PATH = OUTPUT_DIR / "processed_data.npz"

# 1. Load processed dataset
data = np.load(DATA_PATH, allow_pickle=True)

X_train = data["X_train"]
X_test = data["X_test"]
y_train = data["y_train"]
y_test = data["y_test"]

target_classes = data["target_classes"]

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

# 2. Initialize models
models = {
    "Logistic Regression": LogisticRegression(
        max_iter=2000,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    ),

    "XGBoost": XGBClassifier(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.05,
        objective="multi:softprob",
        num_class=len(target_classes),
        eval_metric="mlogloss",
        random_state=42,
        n_jobs=4
    )
}

# 3. Train and evaluate
results = {}
trained_models = {}

for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test, predictions, average="weighted", zero_division=0
    )
    recall = recall_score(
        y_test, predictions, average="weighted", zero_division=0
    )
    f1 = f1_score(
        y_test, predictions, average="weighted", zero_division=0
    )

    results[name] = {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1_score": float(f1)
    }

    trained_models[name] = model

    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=np.arange(len(target_classes)),
            target_names=target_classes,
            zero_division=0
        )
    )

    # 4. Confusion matrix using Matplotlib
    cm = confusion_matrix(
        y_test,
        predictions,
        labels=np.arange(len(target_classes))
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    image = ax.imshow(cm, cmap="Blues")
    fig.colorbar(image, ax=ax)

    ax.set_title(f"{name} - Confusion Matrix")
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

    ax.set_xticks(range(len(target_classes)))
    ax.set_yticks(range(len(target_classes)))
    ax.set_xticklabels(target_classes, rotation=20)
    ax.set_yticklabels(target_classes)

    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, str(cm[i, j]), ha="center", va="center")

    plt.tight_layout()

    filename = name.lower().replace(" ", "_") + "_confusion_matrix.png"

    plt.savefig(OUTPUT_DIR / filename, dpi=150)
    plt.close()

# 5. Compare models
print("\n========== MODEL COMPARISON ==========")

for name, scores in results.items():
    print(
        name,
        "| Accuracy:",
        round(scores["accuracy"] * 100, 2),
        "%"
    )

# 6. Select best model using weighted F1 score
best_name = max(
    results,
    key=lambda name: results[name]["f1_score"]
)

best_model = trained_models[best_name]

print("\nBest model:", best_name)

# 7. Save best model
joblib.dump(
    best_model,
    OUTPUT_DIR / "best_model.joblib"
)

# 8. Save model comparison
with open(OUTPUT_DIR / "model_results.json", "w") as file:
    json.dump(results, file, indent=4)

print("\nAll models trained successfully!")
print("Best model saved successfully!")
print("Model results saved successfully!")
