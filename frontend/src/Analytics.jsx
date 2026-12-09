
import { useEffect, useState } from "react";
import {
  Users,
  BrainCircuit,
  GraduationCap,
  Activity,
  RefreshCw,
  ChartNoAxesCombined,
  Target,
  TrendingUp,
  Image as ImageIcon
} from "lucide-react";

import "./App.css";

const API_URL = "https://dropoutshield-ai-api.onrender.com";

function Analytics() {
  const [analytics, setAnalytics] = useState(null);
  const [details, setDetails] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchAnalytics = async () => {
    try {
      setLoading(true);
      setError("");

      const [analyticsResponse, detailsResponse] = await Promise.all([
        fetch(`${API_URL}/api/analytics`),
        fetch(`${API_URL}/api/analytics/details`)
      ]);

      if (!analyticsResponse.ok || !detailsResponse.ok) {
        throw new Error("Unable to load analytics data from backend.");
      }

      const analyticsData = await analyticsResponse.json();
      const detailsData = await detailsResponse.json();

      setAnalytics(analyticsData);
      setDetails(detailsData);
    } catch (err) {
      setError(err.message || "Unable to load analytics.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAnalytics();
  }, []);

  if (loading) {
    return (
      <div className="analytics-loading">
        <RefreshCw className="spin" size={30} />
        <p>Loading AI analytics...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="analytics-error">
        <h2>Analytics unavailable</h2>
        <p>{error}</p>
        <button className="primary-button" onClick={fetchAnalytics}>
          Retry
        </button>
      </div>
    );
  }

  if (!analytics || !details) return null;

  const outcomes = analytics.outcome_distribution || {};
  const baseline = analytics.model_performance || {};
  const improvements = details.improvement_performance || {};
  const selectedModel = details.selected_model || analytics.selected_model;
  const selectedMetrics = improvements[selectedModel] || analytics.selected_model_metrics || {};
  const total = analytics.total_records || 0;

  // Support the actual backend response key and the older key.
  const confusionMatrices =
    details.confusion_matrix_images ||
    details.confusion_matrices ||
    {};

  const outcomeColors = {
    Dropout: "#f87171",
    Enrolled: "#fbbf24",
    Graduate: "#34d399"
  };

  const outcomeIcons = {
    Dropout: "⚠️",
    Enrolled: "📚",
    Graduate: "🎓"
  };

  const imageUrl = (path) => {
    if (!path) return "";
    return path.startsWith("http") ? path : `${API_URL}${path}`;
  };

  const ImagePanel = ({ title, description, src }) => (
    <div className="analytics-image-panel">
      <div className="analytics-panel-heading">
        <h3>{title}</h3>
        <ImageIcon size={21} />
      </div>

      <p className="panel-description">{description}</p>

      {src ? (
        <div className="analytics-image-container">
          <img
            src={imageUrl(src)}
            alt={title}
            className="analytics-image"
            loading="lazy"
          />
        </div>
      ) : (
        <p className="analytics-note">Image is not available.</p>
      )}
    </div>
  );

  const sortedConfusionMatrices = Object.entries(confusionMatrices).sort(
    ([nameA], [nameB]) => {
      if (nameA === selectedModel) return -1;
      if (nameB === selectedModel) return 1;
      return 0;
    }
  );

  return (
    <div className="analytics-page">

      {/* HEADER */}
      <div className="analytics-header">
        <div>
          <p className="eyebrow">MODEL INSIGHTS</p>
          <h1>Analytics Dashboard</h1>
          <p className="subtitle">
            Explore student outcomes and machine learning performance.
          </p>
        </div>

        <button className="analytics-refresh" onClick={fetchAnalytics}>
          <RefreshCw size={17} />
          Refresh
        </button>
      </div>

      {/* STATISTICS */}
      <section className="analytics-stats">

        <div className="analytics-stat-card">
          <Users />
          <p>Total Dataset Records</p>
          <h2>{total.toLocaleString()}</h2>
          <span>Student records</span>
        </div>

        <div className="analytics-stat-card">
          <BrainCircuit />
          <p>Selected Model</p>
          <h2>{selectedModel}</h2>
          <span>Improved model comparison winner</span>
        </div>

        <div className="analytics-stat-card">
          <GraduationCap />
          <p>Output Classes</p>
          <h2>{analytics.output_classes}</h2>
          <span>Student outcomes</span>
        </div>

        <div className="analytics-stat-card">
          <Activity />
          <p>Input Features</p>
          <h2>{analytics.input_features}</h2>
          <span>Model variables</span>
        </div>

      </section>

      {/* BEST MODEL PERFORMANCE */}
      <section className="analytics-panel selected-performance-panel">

        <div className="analytics-panel-heading">
          <div>
            <h3>Best Improved Model Performance</h3>
            <p className="panel-description">
              Selected using the highest weighted F1-score.
            </p>
          </div>
          <Target size={24} />
        </div>

        <div className="selected-performance-grid">
          <div>
            <span>Accuracy</span>
            <strong>{selectedMetrics.accuracy ?? "--"}%</strong>
          </div>

          <div>
            <span>Precision</span>
            <strong>{selectedMetrics.precision ?? "--"}%</strong>
          </div>

          <div>
            <span>Recall</span>
            <strong>{selectedMetrics.recall ?? "--"}%</strong>
          </div>

          <div>
            <span>Weighted F1-score</span>
            <strong>{selectedMetrics.f1_score ?? "--"}%</strong>
          </div>
        </div>

        <div className="selected-model">
          <BrainCircuit size={22} />
          <div>
            <strong>{selectedModel}</strong>
            <span>Best model in the saved improvement comparison</span>
          </div>
        </div>

      </section>

      {/* OUTCOME DISTRIBUTION AND BASELINE */}
      <section className="analytics-grid">

        <div className="analytics-panel">
          <div className="analytics-panel-heading">
            <h3>Student Outcome Distribution</h3>
            <ChartNoAxesCombined size={22} />
          </div>

          <p className="panel-description">
            Actual distribution across the three target classes.
          </p>

          <div className="outcome-list">
            {Object.entries(outcomes).map(([name, count]) => {
              const percentage = total ? (count / total) * 100 : 0;

              return (
                <div className="outcome-item" key={name}>
                  <div className="outcome-label">
                    <span>{outcomeIcons[name]} {name}</span>
                    <strong>{count.toLocaleString()}</strong>
                  </div>

                  <div className="outcome-track">
                    <div
                      className="outcome-fill"
                      style={{
                        width: `${percentage}%`,
                        backgroundColor: outcomeColors[name] || "#60a5fa"
                      }}
                    />
                  </div>

                  <span className="outcome-percentage">
                    {percentage.toFixed(2)}%
                  </span>
                </div>
              );
            })}
          </div>
        </div>

        <div className="analytics-panel">
          <div className="analytics-panel-heading">
            <h3>Baseline Model Performance</h3>
            <BrainCircuit size={22} />
          </div>

          <p className="panel-description">
            Original model evaluation results before improvement.
          </p>

          <div className="performance-table-wrapper">
            <table className="performance-table">
              <thead>
                <tr>
                  <th>Model</th>
                  <th>Accuracy</th>
                  <th>Precision</th>
                  <th>Recall</th>
                  <th>F1-score</th>
                </tr>
              </thead>

              <tbody>
                {Object.entries(baseline).map(([name, metrics]) => (
                  <tr key={name}>
                    <td>{name}</td>
                    <td>{metrics.accuracy}%</td>
                    <td>{metrics.precision}%</td>
                    <td>{metrics.recall}%</td>
                    <td>{metrics.f1_score}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

      </section>

      {/* MODEL IMPROVEMENT COMPARISON */}
      <section className="analytics-panel improvement-panel">

        <div className="analytics-panel-heading">
          <div>
            <h3>Model Improvement Comparison</h3>
            <p className="panel-description">
              Baseline, class-weight balancing and SMOTE comparison.
            </p>
          </div>
          <TrendingUp size={23} />
        </div>

        <div className="performance-table-wrapper">
          <table className="performance-table">
            <thead>
              <tr>
                <th>Model</th>
                <th>Accuracy</th>
                <th>Precision</th>
                <th>Recall</th>
                <th>Weighted F1</th>
              </tr>
            </thead>

            <tbody>
              {Object.entries(improvements).map(([name, metrics]) => (
                <tr
                  key={name}
                  className={name === selectedModel ? "best-model-row" : ""}
                >
                  <td>
                    {name}
                    {name === selectedModel && (
                      <span className="best-model-label"> BEST</span>
                    )}
                  </td>
                  <td>{metrics.accuracy}%</td>
                  <td>{metrics.precision}%</td>
                  <td>{metrics.recall}%</td>
                  <td>{metrics.f1_score}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

      </section>

      {/* FEATURE IMPORTANCE */}
      <section className="analytics-visual-grid">

        <ImagePanel
          title="Feature Importance"
          description="Top features identified by the Random Forest model."
          src={details.feature_importance?.image_url}
        />

        <ImagePanel
          title="Permutation Importance"
          description="Feature importance evaluated by permutation analysis."
          src={details.permutation_importance?.image_url}
        />

      </section>

      {/* OUTCOME DISTRIBUTION IMAGE */}
      {details.outcome_distribution_image?.image_url && (
        <section className="analytics-visual-grid">
          <ImagePanel
            title="Outcome Distribution Chart"
            description="Visual representation of the dataset outcome classes."
            src={details.outcome_distribution_image.image_url}
          />
        </section>
      )}

      {/* CONFUSION MATRICES */}
      <section className="analytics-panel confusion-section">

        <div className="analytics-panel-heading">
          <div>
            <h3>Model Confusion Matrices</h3>
            <p className="panel-description">
              Compare actual versus predicted student outcomes
              across baseline and improved models.
            </p>
          </div>
          <ChartNoAxesCombined size={23} />
        </div>

        <div className="analytics-visual-grid">
          {sortedConfusionMatrices.map(([modelName, data]) => (
            <ImagePanel
              key={modelName}
              title={modelName}
              description={
                modelName === selectedModel
                  ? "Selected improved model test-set confusion matrix."
                  : "Model test-set confusion matrix."
              }
              src={data.image_url}
            />
          ))}
        </div>

        {sortedConfusionMatrices.length === 0 && (
          <p className="analytics-note">
            No confusion matrix images were returned by the backend.
          </p>
        )}

        <p className="analytics-note">
          The selected improved model matrix is displayed first.
        </p>

      </section>

      <footer className="analytics-footer">
        DropoutShield AI · Student Outcome Analytics
      </footer>

    </div>
  );
}

export default Analytics;