# 🎓 DropoutShield AI

### AI-Powered Student Dropout Prediction and Academic Success Analytics

**Transforming Educational Data into Meaningful Academic Insights.**

DropoutShield AI is a full-stack machine learning application designed to analyze student academic and socio-economic data and classify student outcomes into three categories: **Dropout, Enrolled, and Graduate**.

The application integrates machine learning, a FastAPI backend, and a React-based frontend to provide student outcome predictions, interactive analytics, and model performance insights.

---

## 1. Key Features

- **Student Outcome Prediction:** Predicts student academic outcomes using a trained machine learning model.
- **Three-Class Classification:** Identifies Dropout, Enrolled, and Graduate categories.
- **Interactive Dashboard:** Displays student outcome distribution and model performance.
- **Advanced Analytics:** Provides feature importance, permutation importance, and confusion matrix visualizations.
- **Model Comparison:** Evaluates Logistic Regression, Random Forest, and XGBoost.
- **Model Improvement:** Implements Balanced Random Forest and SMOTE-based classification.
- **Sample Predictions:** Includes sample student records for testing all three outcome categories.

## 2. Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, Vite, CSS |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn, XGBoost |
| Data Processing | NumPy, Python CSV |
| Data Visualization | Matplotlib |
| Model Serialization | Joblib |
| API Documentation | FastAPI Swagger UI |
| Version Control | Git, GitHub |

## 3. System Architecture

The application follows a modular full-stack architecture.

```text
                USER
                  |
                  v
          REACT FRONTEND
                  |
                  v
           FASTAPI BACKEND
                  |
          +-------+-------+
          |               |
          v               v
     MODEL LOADER      ANALYTICS
          |
          v
     PREPROCESSING
          |
          v
    TRAINED ML MODEL
          |
          v
   STUDENT PREDICTION
          |
          v
    DASHBOARD RESULT
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Frontend | User interface, prediction forms, and dashboard |
| Backend | API handling and prediction processing |
| Model Loader | Loads trained model and preprocessing artifacts |
| ML Model | Performs student outcome classification |
| Analytics | Provides model evaluation and visualizations |

## 4. Dataset Information

**Dataset:** Predict Students' Dropout and Academic Success

- Total Records: 4,424
- Input Features: 36
- Target Variable: Student Academic Outcome
- Classification Type: Multiclass Classification

### Student Outcome Distribution

| Outcome | Records |
|---|---:|
| Dropout | 1,421 |
| Enrolled | 794 |
| Graduate | 2,209 |
| **Total** | **4,424** |

The dataset contains academic, demographic, and socio-economic information.

## 5. Machine Learning Approach

The project evaluates multiple classification algorithms.

### Models Implemented

1. Logistic Regression
2. Random Forest
3. XGBoost
4. Balanced Random Forest
5. SMOTE Random Forest

### Data Preprocessing

- Dataset loading and validation
- Missing-value handling using median imputation
- Target label encoding
- Stratified train-test splitting
- Feature standardization
- SMOTE-based class balancing on training data

### Model Selection

The final model was selected based on weighted F1-score.

**Selected Model: SMOTE Random Forest**

## 6. Model Performance

### Final Evaluation Metrics

| Metric | Score |
|---|---:|
| Accuracy | 76.16% |
| Weighted Precision | 76.92% |
| Weighted Recall | 76.16% |
| Weighted F1-Score | 76.32% |

### Class-wise Performance

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Dropout | 83% | 71% | 77% |
| Enrolled | 49% | 55% | 52% |
| Graduate | 83% | 87% | 85% |

The selected model achieves a weighted F1-score of 76.32%. The Enrolled category has comparatively lower classification performance and remains an area for improvement.

*All evaluation metrics are based on the held-out test dataset.*

## 7. Project Structure

```text
DropoutShield-AI/
│
├── backend/
│   ├── main.py
│   ├── model_loader.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── Prediction.jsx
│   │   ├── Analytics.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── ml_model/
│   ├── dataset/
│   ├── outputs/
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train_model.py
│   ├── model_improvement.py
│   ├── model_analysis.py
│   ├── permutation_analysis.py
│   ├── visualization.py
│   └── predict.py
│
├── tests/
│   └── test_prediction_samples.py
│
├── docs/
├── .gitignore
└── README.md
```

## 8. Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Srihari-Zenith/-DropoutShield-AI.git
cd DropoutShield-AI
```

### Step 2: Backend Setup

Navigate to the backend directory:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Start the backend server:

```powershell
python -m uvicorn main:app --reload --port 8000
```

Backend URL:

`http://127.0.0.1:8000`

API Documentation:

`http://127.0.0.1:8000/docs`

### Step 3: Frontend Setup

Open another terminal from the project root:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL:

`http://localhost:5173`

Both backend and frontend servers must be running to use the locally hosted application.

## 9. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome endpoint |
| GET | `/api/health` | Backend health check |
| POST | `/api/predict` | Student outcome prediction |
| GET | `/api/analytics` | General analytics |
| GET | `/api/analytics/details` | Advanced analytics |
| GET | `/api/analytics/images/{image_name}` | Analytics visualizations |

Interactive API testing is available through FastAPI Swagger UI.

## 10. Analytics and Visualization

The application provides the following analytical components:

- Student outcome distribution
- Model performance comparison
- Feature importance analysis
- Permutation importance analysis
- Confusion matrices
- Classification reports
- Model improvement comparison

## 11. Testing and Validation

Sample prediction scenarios were tested through the frontend.

| Test Scenario | Expected Outcome |
|---|---|
| Dropout Sample | Dropout |
| Enrolled Sample | Enrolled |
| Graduate Sample | Graduate |

All three sample prediction scenarios were successfully tested.

Backend API integration and analytics visualizations were also verified.

## 12. Limitations

- Predictions are based on patterns learned from historical student data.
- Classification performance varies across outcome categories.
- The Enrolled category has comparatively lower predictive performance.
- Model confidence scores are estimates, not guarantees of future outcomes.
- Predictions should not be used as the sole basis for decisions concerning individual students.

## 13. Future Enhancements

- Improve classification performance for the Enrolled category.
- Explore advanced machine learning and deep learning algorithms.
- Introduce detailed student risk analysis.
- Enhance dashboard analytics and visualization.
- Deploy the application on a public cloud platform.


## 14. Disclaimer

DropoutShield AI is an educational and analytical project developed to explore machine learning applications in student academic outcome analysis.

Predictions are based on historical data patterns and should be interpreted responsibly. They do not guarantee future student outcomes.

## 🌐 Live Deployment

- **Frontend:** [DropoutShield AI](https://dropout-shield-ai.vercel.app)
- **Backend API:** https://dropoutshield-ai-api.onrender.com
- **API Health Check:** https://dropoutshield-ai-api.onrender.com/api/health

The frontend is hosted on Vercel and the backend API is hosted on Render.

---

**DropoutShield AI – Transforming Educational Data into Actionable Insights.**