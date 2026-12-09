:::writing{variant="document" id="62841"}
# DropoutShield AI 🎓

### AI-Powered Student Dropout Prediction and Academic Success Analytics

DropoutShield AI is a machine learning-based web application designed to analyze student academic and socio-economic data and classify student outcomes into three categories: **Dropout, Enrolled, and Graduate**.

The platform combines machine learning predictions, interactive analytics, and data visualizations to support data-driven understanding of student academic outcomes.

## 🚀 Key Features

- **Student Outcome Prediction:** Predicts student status using a trained machine learning model.
- **Three-Class Classification:** Dropout, Enrolled, and Graduate.
- **Interactive Dashboard:** Displays student outcome distribution and model performance.
- **Advanced Analytics:** Presents feature importance, permutation importance, and confusion matrices.
- **Model Comparison:** Compares Logistic Regression, Random Forest, and XGBoost.
- **SMOTE-Based Model Improvement:** Evaluates class balancing techniques to improve classification performance.
- **Sample Predictions:** Includes sample inputs for testing all three outcome classes.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, Vite, CSS |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn, XGBoost |
| Data Processing | NumPy, CSV |
| Model Storage | Joblib |
| Data Visualization | Matplotlib |
| API Testing | FastAPI Swagger UI |

## 🧠 Machine Learning Models

The project evaluates the following classification algorithms:

1. Logistic Regression
2. Random Forest
3. XGBoost
4. Balanced Random Forest
5. SMOTE Random Forest

**Selected Model:** SMOTE Random Forest

### Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 76.16% |
| Weighted Precision | 76.92% |
| Weighted Recall | 76.16% |
| Weighted F1-Score | 76.32% |

### Class-wise F1-Score

| Class | F1-Score |
|---|---:|
| Dropout | 77% |
| Enrolled | 52% |
| Graduate | 85% |

*Note: Model performance is based on the held-out test dataset. Predictions are model estimates and should not be treated as guaranteed future student outcomes.*

## 📂 Project Structure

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

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DropoutShield-AI
```

### 2. Backend Setup

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Start the backend:

```powershell
python -m uvicorn main:app --reload --port 8000
```

Backend API:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the application:

`http://localhost:5173`

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome |
| GET | `/api/health` | Health check |
| POST | `/api/predict` | Student outcome prediction |
| GET | `/api/analytics` | General analytics |
| GET | `/api/analytics/details` | Advanced analytics |
| GET | `/api/analytics/images/{image_name}` | Analytics images |

## 📊 Analytics and Visualization

The application includes:

- Student outcome distribution
- Model performance comparison
- Feature importance analysis
- Permutation importance analysis
- Confusion matrices
- Classification reports
- Model improvement comparison

## 📁 Dataset

This project uses the **Predict Students' Dropout and Academic Success** dataset from the UCI Machine Learning Repository.

The dataset contains 4,424 student records and 36 input features, with three target classes.

## ⚠️ Disclaimer

DropoutShield AI is an educational and analytical project. Its predictions are based on historical dataset patterns and should not be used as the sole basis for decisions concerning individual students.

## 👨‍💻 Project Status

Machine learning development, backend API integration, frontend development, analytics integration, and sample prediction testing have been completed.

Live deployment is planned.

---

**DropoutShield AI – Using Machine Learning to Understand Student Academic Outcomes.**
:::