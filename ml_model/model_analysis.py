
import numpy as np
import joblib
import matplotlib.pyplot as plt

from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load best model
model = joblib.load(OUTPUT_DIR / "best_model.joblib")

# Load feature names
data = np.load(
    OUTPUT_DIR / "processed_data.npz",
    allow_pickle=True
)

feature_names = data["feature_names"]

# Extract feature importance
if not hasattr(model, "feature_importances_"):
    raise ValueError(
        "Selected model does not support feature importance."
    )

importance = model.feature_importances_

# Sort features
indices = np.argsort(importance)[::-1]

top_n = min(15, len(feature_names))
top_indices = indices[:top_n]

top_features = feature_names[top_indices]
top_importance = importance[top_indices]

# Print feature importance
print("\n========== FEATURE IMPORTANCE ==========")

for name, score in zip(top_features, top_importance):
    print(f"{name}: {score:.4f}")

# Visualize
plt.figure(figsize=(12, 7))

plt.barh(
    top_features[::-1],
    top_importance[::-1]
)

plt.xlabel("Feature Importance")
plt.ylabel("Student Features")
plt.title("DropoutShield AI - Top 15 Important Features")

plt.tight_layout()

# Save graph
plt.savefig(
    OUTPUT_DIR / "feature_importance.png",
    dpi=150
)

plt.close()

print("\nFeature importance analysis completed!")
print("Graph saved successfully!")
