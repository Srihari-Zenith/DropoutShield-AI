
import { useState } from "react";
import {
  BrainCircuit,
  LoaderCircle,
  FileDown
} from "lucide-react";

const API_URL = "https://dropoutshield-ai-api.onrender.com";

const SAMPLE_FILES = {
  Dropout: "/outputs/test_dropout.json",
  Enrolled: "/outputs/test_enrolled.json",
  Graduate: "/outputs/test_graduate.json"
};

function Prediction() {
  const [features, setFeatures] = useState({});
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [sampleLoading, setSampleLoading] = useState(false);
  const [selectedSample, setSelectedSample] = useState("");

  const updateFeature = (name, value) => {
    setFeatures((previous) => ({
      ...previous,
      [name]: value === "" ? null : Number(value)
    }));

    setResult(null);
  };

  // Load one of the three sample students
  const loadSampleStudent = async (sampleName) => {
    setSampleLoading(true);
    setError("");
    setResult(null);
    setSelectedSample(sampleName);

    try {
      const response = await fetch(SAMPLE_FILES[sampleName]);

      if (!response.ok) {
        throw new Error(
          `${sampleName} sample file not found. Check frontend/public/outputs folder.`
        );
      }

      const data = await response.json();

      if (
        !data.features ||
        Object.keys(data.features).length !== 36
      ) {
        throw new Error(
          "Sample file must contain exactly 36 features."
        );
      }

      setFeatures(data.features);
    } catch (err) {
      setError(err.message || "Unable to load sample student.");
      setSelectedSample("");
    } finally {
      setSampleLoading(false);
    }
  };

  // Generate prediction
  const handlePredict = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");
    setResult(null);

    try {
      if (Object.keys(features).length !== 36) {
        throw new Error(
          "Please load a sample student or enter all 36 features."
        );
      }

      const response = await fetch(`${API_URL}/api/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ features })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : JSON.stringify(data.detail)
        );
      }

      setResult(data);
    } catch (err) {
      setError(
        err.message || "Unable to connect to prediction API."
      );
    } finally {
      setLoading(false);
    }
  };

  const featureLabels = {
    "Marital status": "Marital status",
    "Application mode": "Application mode",
    "Application order": "Application order",
    "Course": "Course",
    "Daytime/evening attendance": "Daytime/evening attendance",
    "Previous qualification": "Previous qualification",
    "Previous qualification (grade)": "Previous qualification (grade)",
    "Nacionality": "Nacionality",
    "Mother's qualification": "Mother's qualification",
    "Father's qualification": "Father's qualification",
    "Mother's occupation": "Mother's occupation",
    "Father's occupation": "Father's occupation",
    "Admission grade": "Admission grade",
    "Displaced": "Displaced",
    "Educational special needs": "Educational special needs",
    "Debtor": "Debtor",
    "Tuition fees up to date": "Tuition fees up to date",
    "Gender": "Gender",
    "Scholarship holder": "Scholarship holder",
    "Age at enrollment": "Age at enrollment",
    "International": "International",
    "Curricular units 1st sem (credited)": "Curricular units 1st sem (credited)",
    "Curricular units 1st sem (enrolled)": "Curricular units 1st sem (enrolled)",
    "Curricular units 1st sem (evaluations)": "Curricular units 1st sem (evaluations)",
    "Curricular units 1st sem (approved)": "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)": "Curricular units 1st sem (grade)",
    "Curricular units 1st sem (without evaluations)": "Curricular units 1st sem (without evaluations)",
    "Curricular units 2nd sem (credited)": "Curricular units 2nd sem (credited)",
    "Curricular units 2nd sem (enrolled)": "Curricular units 2nd sem (enrolled)",
    "Curricular units 2nd sem (evaluations)": "Curricular units 2nd sem (evaluations)",
    "Curricular units 2nd sem (approved)": "Curricular units 2nd sem (approved)",
    "Curricular units 2nd sem (grade)": "Curricular units 2nd sem (grade)",
    "Curricular units 2nd sem (without evaluations)": "Curricular units 2nd sem (without evaluations)",
    "Unemployment rate": "Unemployment rate",
    "Inflation rate": "Inflation rate",
    "GDP": "GDP"
  };

  return (
    <div className="prediction-page">

      <div className="prediction-page-header">
        <div>
          <p className="eyebrow">AI PREDICTION ENGINE</p>
          <h1>Student Prediction</h1>
          <p className="subtitle">
            Enter all 36 dataset features to predict the academic outcome.
          </p>
        </div>

        <BrainCircuit size={32} color="#60a5fa" />
      </div>

      <form className="prediction-form" onSubmit={handlePredict}>

        <h2>Student Academic Information</h2>

        <p className="form-note">
          Feature names must match the model's expected input names exactly.
        </p>

        <div className="sample-selector">
          <p>Select a sample student to test the prediction model:</p>

          <div className="sample-buttons">
            {Object.keys(SAMPLE_FILES).map((sampleName) => (
              <button
                key={sampleName}
                type="button"
                className={`sample-button ${
                  selectedSample === sampleName ? "selected-sample" : ""
                }`}
                onClick={() => loadSampleStudent(sampleName)}
                disabled={sampleLoading || loading}
              >
                {sampleLoading && selectedSample === sampleName ? (
                  <LoaderCircle className="spin" size={17} />
                ) : (
                  <FileDown size={17} />
                )}
                {sampleName} Sample
              </button>
            ))}
          </div>

          {selectedSample && !sampleLoading && (
            <p className="sample-status">
              {selectedSample} sample loaded successfully.
            </p>
          )}
        </div>

        <div className="feature-grid">
          {Object.entries(featureLabels).map(([label, name]) => (
            <label className="feature-field" key={name}>
              <span>{label}</span>

              <input
                type="number"
                step="any"
                value={features[name] ?? ""}
                onChange={(event) =>
                  updateFeature(name, event.target.value)
                }
                placeholder="Enter value"
              />
            </label>
          ))}
        </div>

        <button
          type="submit"
          className="primary-button predict-submit"
          disabled={loading || sampleLoading}
        >
          {loading ? (
            <>
              <LoaderCircle className="spin" size={18} />
              Predicting...
            </>
          ) : (
            <>
              Generate Prediction
              <BrainCircuit size={18} />
            </>
          )}
        </button>

      </form>

      {error && (
        <div className="prediction-error">
          {error}
        </div>
      )}

      {result && (
        <div className="prediction-result">
          <p>AI PREDICTION RESULT</p>
          <h2>{result.prediction}</h2>

          <div className="result-score">
            Model score: {result.confidence}%
          </div>

          <span>Prediction generated successfully</span>
        </div>
      )}

    </div>
  );
}

export default Prediction;
