
from pathlib import Path
import joblib

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "ml_model" / "outputs"

# Load improved trained model
model_path = OUTPUT_DIR / "improved_best_model.joblib"
preprocessing_path = OUTPUT_DIR / "preprocessing_artifacts.joblib"

if not model_path.exists():
    raise FileNotFoundError(
        f"Improved model not found: {model_path}"
    )

if not preprocessing_path.exists():
    raise FileNotFoundError(
        f"Preprocessing artifacts not found: {preprocessing_path}"
    )

model = joblib.load(model_path)
preprocessing = joblib.load(preprocessing_path)

# Extract preprocessing components
median_values = preprocessing["median_values"]
scaler = preprocessing["scaler"]
label_encoder = preprocessing["label_encoder"]
feature_names = preprocessing["feature_names"]

print("Improved model loaded successfully!")
print("Preprocessing artifacts loaded successfully!")
print("Number of features:", len(feature_names))
print("Model type:", type(model).__name__)
