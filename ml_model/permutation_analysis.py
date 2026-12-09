
import numpy as np
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.inspection import permutation_importance

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load model and test data
model = joblib.load(OUTPUT_DIR / "best_model.joblib")

data = np.load(
    OUTPUT_DIR / "processed_data.npz",
    allow_pickle=True
)

X_test = data["X_test"]
y_test = data["y_test"]
feature_names = data["feature_names"]

print("Calculating permutation importance...")

# Calculate importance
result = permutation_importance(
    model,
    X_test,
    y_test,
    n_repeats=5,
    random_state=42,
    scoring="f1_weighted",
    n_jobs=-1
)

# Sort importance
indices = np.argsort(result.importances_mean)[::-1]

top_n = min(15, len(feature_names))
top_indices = indices[:top_n]

print("\nTOP 15 IMPORTANT FEATURES")

for index in top_indices:
    print(
        f"{feature_names[index]}: "
        f"{result.importances_mean[index]:.4f}"
    )

# Visualization
plt.figure(figsize=(12, 7))

plt.barh(
    feature_names[top_indices][::-1],
    result.importances_mean[top_indices][::-1]
)

plt.xlabel("Mean decrease in weighted F1 score")
plt.title("DropoutShield AI - Permutation Importance")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "permutation_importance.png",
    dpi=150
)

plt.close()

print("\nPermutation analysis completed!")
print("Graph saved successfully!")
