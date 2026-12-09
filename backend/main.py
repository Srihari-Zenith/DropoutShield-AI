
import csv
import json
from pathlib import Path

import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from model_loader import (
    model,
    median_values,
    scaler,
    label_encoder,
    feature_names
)

# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "ml_model" / "outputs"

DATASET_PATH = BASE_DIR / "ml_model" / "dataset" / "data.csv"

MODEL_RESULTS_PATH = OUTPUT_DIR / "model_results.json"
IMPROVEMENT_RESULTS_PATH = OUTPUT_DIR / "improvement_results.json"
FINAL_EVALUATION_PATH = OUTPUT_DIR / "final_model_evaluation.json"
CLASSIFICATION_REPORTS_PATH = OUTPUT_DIR / "classification_reports.json"
CONFUSION_MATRIX_RESULTS_PATH = OUTPUT_DIR / "confusion_matrix_results.json"

# ==========================================
# ANALYTICS IMAGE FILES
# ==========================================

ANALYTICS_IMAGES = {
    "feature_importance": "feature_importance.png",
    "permutation_importance": "permutation_importance.png",
    "outcome_distribution": "outcome_distribution.png",

    "logistic_regression_confusion_matrix":
        "logistic_regression_confusion_matrix.png",

    "random_forest_confusion_matrix":
        "random_forest_confusion_matrix.png",

    "xgboost_confusion_matrix":
        "xgboost_confusion_matrix.png",

    "baseline_random_forest_confusion_matrix":
        "baseline_random_forest_confusion_matrix.png",

    "balanced_random_forest_confusion_matrix":
        "balanced_random_forest_confusion_matrix.png",

    "smote_random_forest_confusion_matrix":
        "smote_random_forest_confusion_matrix.png"
}

# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="DropoutShield AI",
    description="Student Dropout Prediction and Analytics API",
    version="3.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# HOME AND HEALTH
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to DropoutShield AI",
        "status": "Backend running successfully",
        "version": "3.1.0"
    }

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "project": "DropoutShield AI",
        "model": type(model).__name__,
        "features": len(feature_names)
    }

# ==========================================
# STUDENT INPUT MODEL
# ==========================================

class StudentInput(BaseModel):
    features: dict[str, float | None]

# ==========================================
# STUDENT PREDICTION API
# ==========================================

@app.post("/api/predict")
def predict_student(student: StudentInput):

    try:
        supplied_features = student.features

        expected = set(feature_names)
        received = set(supplied_features)

        missing = expected - received
        extra = received - expected

        if missing or extra:
            raise HTTPException(
                status_code=422,
                detail={
                    "missing_features": sorted(missing),
                    "unexpected_features": sorted(extra)
                }
            )

        values = []

        for name in feature_names:
            value = supplied_features[name]

            if value is not None and not np.isfinite(value):
                raise HTTPException(
                    status_code=422,
                    detail=f"Invalid value for {name}"
                )

            values.append(
                np.nan if value is None else float(value)
            )

        input_array = np.array(values, dtype=float)

        missing_positions = np.where(np.isnan(input_array))[0]

        input_array[missing_positions] = median_values[
            missing_positions
        ]

        input_array = input_array.reshape(1, -1)

        scaled_input = scaler.transform(input_array)

        prediction = model.predict(scaled_input)

        predicted_label = label_encoder.inverse_transform(
            prediction.astype(int)
        )[0]

        probabilities = model.predict_proba(scaled_input)[0]

        confidence = float(np.max(probabilities)) * 100

        return {
            "prediction": str(predicted_label),
            "confidence": round(confidence, 2),
            "status": "success"
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

# ==========================================
# HELPER: LOAD JSON FILE
# ==========================================

def load_json_file(file_path: Path):

    if not file_path.is_file():
        raise FileNotFoundError(str(file_path))

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

# ==========================================
# HELPER: FORMAT MODEL METRICS
# ==========================================

def format_metrics(results):

    formatted = {}

    for model_name, metrics in results.items():

        formatted[model_name] = {
            "accuracy": round(metrics["accuracy"] * 100, 2),
            "precision": round(metrics["precision"] * 100, 2),
            "recall": round(metrics["recall"] * 100, 2),
            "f1_score": round(metrics["f1_score"] * 100, 2)
        }

    return formatted

# ==========================================
# HELPER: FORMAT CLASS-WISE METRICS
# ==========================================

def format_class_metrics(class_report):

    formatted = {}

    for class_name, metrics in class_report.items():

        if not isinstance(metrics, dict):
            continue

        required_keys = (
            "precision",
            "recall",
            "f1-score",
            "support"
        )

        if not all(key in metrics for key in required_keys):
            continue

        formatted[class_name] = {
            "precision": round(metrics["precision"] * 100, 2),
            "recall": round(metrics["recall"] * 100, 2),
            "f1_score": round(metrics["f1-score"] * 100, 2),
            "support": int(metrics["support"])
        }

    return formatted

# ==========================================
# HELPER: DATASET OUTCOME DISTRIBUTION
# ==========================================

def get_outcome_distribution():

    outcome_counts = {
        "Dropout": 0,
        "Enrolled": 0,
        "Graduate": 0
    }

    if not DATASET_PATH.is_file():
        raise FileNotFoundError(str(DATASET_PATH))

    with open(
        DATASET_PATH,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file, delimiter=";")

        for row in reader:

            target = row.get("Target", "").strip()

            if target in outcome_counts:
                outcome_counts[target] += 1

    return outcome_counts

# ==========================================
# ANALYTICS API
# ==========================================

@app.get("/api/analytics")
def get_analytics():

    try:
        model_results = load_json_file(MODEL_RESULTS_PATH)

        baseline_performance = format_metrics(model_results)

        improvement_results = load_json_file(
            IMPROVEMENT_RESULTS_PATH
        )

        improvement_performance = format_metrics(
            improvement_results
        )

        final_evaluation = load_json_file(
            FINAL_EVALUATION_PATH
        )

        best_model_name = final_evaluation["selected_model"]

        best_model_metrics = format_metrics({
            best_model_name: final_evaluation["overall_metrics"]
        })[best_model_name]

        outcome_counts = get_outcome_distribution()

        return {
            "status": "success",
            "total_records": sum(outcome_counts.values()),
            "outcome_distribution": outcome_counts,

            "model_performance": baseline_performance,

            "improvement_performance": improvement_performance,

            "selected_model": best_model_name,

            "selected_model_metrics": best_model_metrics,

            "input_features": len(feature_names),

            "output_classes": len(outcome_counts),

            "loaded_model_type": type(model).__name__
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=f"Required analytics file not found: {error}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

# ==========================================
# ADVANCED ANALYTICS API
# ==========================================

@app.get("/api/analytics/details")
def get_analytics_details():

    try:
        improvement_results = load_json_file(
            IMPROVEMENT_RESULTS_PATH
        )

        final_evaluation = load_json_file(
            FINAL_EVALUATION_PATH
        )

        classification_reports = load_json_file(
            CLASSIFICATION_REPORTS_PATH
        )

        confusion_data = load_json_file(
            CONFUSION_MATRIX_RESULTS_PATH
        )

        best_model_name = final_evaluation["selected_model"]

        selected_class_report = (
            final_evaluation["class_wise_metrics"]
        )

        # Confusion matrix image filenames
        confusion_images = {
            "Baseline Random Forest":
                "baseline_random_forest_confusion_matrix.png",

            "Balanced Random Forest":
                "balanced_random_forest_confusion_matrix.png",

            "SMOTE Random Forest":
                "smote_random_forest_confusion_matrix.png"
        }

        confusion_image_urls = {
            name: {
                "image_url": f"/api/analytics/images/{filename}"
            }
            for name, filename in confusion_images.items()
        }

        return {
            "status": "success",

            "selected_model": best_model_name,

            "final_model_metrics": format_metrics({
                best_model_name: final_evaluation["overall_metrics"]
            })[best_model_name],

            "class_wise_metrics": format_class_metrics(
                selected_class_report
            ),

            "improvement_performance": format_metrics(
                improvement_results
            ),

            "all_classification_reports": classification_reports,

            "confusion_matrix": {
                "class_labels": confusion_data["class_labels"],
                "matrices": confusion_data["matrices"]
            },

            "confusion_matrix_images": confusion_image_urls,

            "feature_importance": {
                "title": "Random Forest Feature Importance",
                "image_url":
                    "/api/analytics/images/feature_importance.png"
            },

            "permutation_importance": {
                "title": "Permutation Importance",
                "image_url":
                    "/api/analytics/images/permutation_importance.png"
            },

            "outcome_distribution_image": {
                "image_url":
                    "/api/analytics/images/outcome_distribution.png"
            }
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=f"Analytics file not found: {error}"
        )

    except KeyError as error:
        raise HTTPException(
            status_code=500,
            detail=f"Missing expected evaluation field: {error}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

# ==========================================
# ANALYTICS IMAGE SERVING API
# ==========================================

@app.get("/api/analytics/images/{image_name}")
def get_analytics_image(image_name: str):

    allowed_images = set(ANALYTICS_IMAGES.values())

    if image_name not in allowed_images:
        raise HTTPException(
            status_code=404,
            detail="Analytics image not found"
        )

    image_path = OUTPUT_DIR / image_name

    if not image_path.is_file():
        raise HTTPException(
            status_code=404,
            detail=f"Image file not found: {image_name}"
        )

    return FileResponse(
        path=str(image_path),
        media_type="image/png",
        filename=image_name
    )