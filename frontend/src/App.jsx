
import {
  LayoutDashboard,
  GraduationCap,
  Users,
  BrainCircuit,
  ChartNoAxesCombined,
  Settings,
  Bell,
  Search,
  ArrowUpRight,
  Activity,
  ShieldCheck,
  ArrowLeft,
  X,
  CheckCircle,
} from "lucide-react";

import { useState } from "react";
import "./App.css";
import Prediction from "./Prediction";
import Analytics from "./Analytics";

function App() {
  const [currentPage, setCurrentPage] = useState("dashboard");
  const [notificationsOpen, setNotificationsOpen] = useState(false);

  const navigateTo = (page) => {
    setCurrentPage(page);
    setNotificationsOpen(false);
  };

  const toggleNotifications = () => {
    setNotificationsOpen((previous) => !previous);
  };

  // Notification panel
  const notificationPanel = notificationsOpen && (
    <div className="notification-panel">
      <div className="notification-header">
        <strong>Notifications</strong>

        <button
          type="button"
          onClick={() => setNotificationsOpen(false)}
          aria-label="Close notifications"
        >
          <X size={18} />
        </button>
      </div>

      <div className="notification-item">
        <CheckCircle size={19} color="#22c55e" />
        <div>
          <strong>System Online</strong>
          <p>DropoutShield AI is running.</p>
        </div>
      </div>

      <div className="notification-item">
        <CheckCircle size={19} color="#22c55e" />
        <div>
          <strong>Backend Connected</strong>
          <p>Prediction API is configured.</p>
        </div>
      </div>

      <div className="notification-item">
        <BrainCircuit size={19} color="#a78bfa" />
        <div>
          <strong>AI Model Active</strong>
          <p>Random Forest model is loaded.</p>
        </div>
      </div>
    </div>
  );

  // Mobile bottom navigation
  const mobileBottomNav = (
    <nav className="mobile-bottom-nav">
      <button
        type="button"
        className={`mobile-nav-item ${
          currentPage === "dashboard" ? "active" : ""
        }`}
        onClick={() => navigateTo("dashboard")}
      >
        <LayoutDashboard size={21} />
        <span>Home</span>
      </button>

      <button
        type="button"
        className={`mobile-nav-item ${
          currentPage === "prediction" ? "active" : ""
        }`}
        onClick={() => navigateTo("prediction")}
      >
        <BrainCircuit size={21} />
        <span>Predict</span>
      </button>

      <button
        type="button"
        className={`mobile-nav-item ${
          currentPage === "analytics" ? "active" : ""
        }`}
        onClick={() => navigateTo("analytics")}
      >
        <ChartNoAxesCombined size={21} />
        <span>Analytics</span>
      </button>

      <button
        type="button"
        className={`mobile-nav-item ${
          notificationsOpen ? "active" : ""
        }`}
        onClick={toggleNotifications}
      >
        <Bell size={21} />
        <span>Alerts</span>
      </button>
    </nav>
  );

  // Prediction page
  if (currentPage === "prediction") {
    return (
      <div className="prediction-screen">
        <button
          type="button"
          onClick={() => navigateTo("dashboard")}
          className="prediction-back-button"
        >
          <ArrowLeft size={17} />
          Back to Dashboard
        </button>

        <Prediction />

        {notificationPanel}
        {mobileBottomNav}
      </div>
    );
  }

  return (
    <div className="app-container">
      {/* DESKTOP SIDEBAR */}
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <GraduationCap size={25} />
          </div>

          <div>
            <h2>DropoutShield</h2>
            <span>AI PLATFORM</span>
          </div>
        </div>

        <p className="menu-label">MAIN MENU</p>

        <nav>
          <button
            type="button"
            className={`nav-item ${
              currentPage === "dashboard" ? "active" : ""
            }`}
            onClick={() => navigateTo("dashboard")}
          >
            <LayoutDashboard size={19} />
            Dashboard
          </button>

          <button
            type="button"
            className="nav-item"
            disabled
          >
            <Users size={19} />
            Students
          </button>

          <button
            type="button"
            className="nav-item"
            onClick={() => navigateTo("prediction")}
          >
            <BrainCircuit size={19} />
            AI Prediction
          </button>

          <button
            type="button"
            className={`nav-item ${
              currentPage === "analytics" ? "active" : ""
            }`}
            onClick={() => navigateTo("analytics")}
          >
            <ChartNoAxesCombined size={19} />
            Analytics
          </button>
        </nav>

        <div className="sidebar-bottom">
          <button
            type="button"
            className="nav-item"
            disabled
          >
            <Settings size={19} />
            Settings
          </button>

          <div className="profile">
            <div className="avatar">DS</div>

            <div>
              <strong>Administrator</strong>
              <span>Project Admin</span>
            </div>
          </div>
        </div>
      </aside>

      {/* MAIN CONTENT */}
      <main className="main-content">
        <header className="topbar">
          <div className="search-box">
            <Search size={18} />
            <input placeholder="Search students..." />
          </div>

          {/* DESKTOP NOTIFICATIONS */}
          <div className="top-actions">
            <button
              type="button"
              className="notification-button"
              onClick={toggleNotifications}
              aria-label="Open notifications"
              aria-expanded={notificationsOpen}
            >
              <Bell size={21} />
              <span className="online-dot"></span>
            </button>

            {notificationPanel}
          </div>
        </header>

        {/* ANALYTICS PAGE */}
        {currentPage === "analytics" ? (
          <Analytics />
        ) : (
          /* DASHBOARD PAGE */
          <>
            <section className="welcome-section">
              <div>
                <p className="eyebrow">OVERVIEW</p>

                <h1>Student Dashboard</h1>

                <p className="subtitle">
                  Monitor student outcomes with AI-powered insights.
                </p>
              </div>

              <div className="system-status">
                <span></span>
                System Online
              </div>
            </section>

            {/* STATISTICS */}
            <section className="stats-grid">
              <div className="stat-card">
                <div className="stat-icon blue">
                  <Users />
                </div>

                <p>Total Dataset Records</p>
                <h2>4,424</h2>
                <span>Student records</span>
              </div>

              <div className="stat-card">
                <div className="stat-icon purple">
                  <BrainCircuit />
                </div>

                <p>AI Model</p>
                <h2>Active</h2>
                <span>Improved Random Forest</span>
              </div>

              <div className="stat-card">
                <div className="stat-icon green">
                  <ShieldCheck />
                </div>

                <p>Prediction API</p>
                <h2>Online</h2>
                <span>Backend connected separately</span>
              </div>

              <div className="stat-card">
                <div className="stat-icon orange">
                  <Activity />
                </div>

                <p>Features</p>
                <h2>36</h2>
                <span>Input variables</span>
              </div>
            </section>

            {/* DASHBOARD CONTENT */}
            <section className="content-grid">
              <div className="panel prediction-panel">
                <div className="panel-heading">
                  <div>
                    <h3>AI Student Prediction</h3>
                    <p>Generate an academic outcome prediction</p>
                  </div>

                  <BrainCircuit size={24} />
                </div>

                <div className="prediction-placeholder">
                  <div className="large-icon">
                    <GraduationCap size={35} />
                  </div>

                  <h2>Predict Student Outcome</h2>

                  <p>
                    Enter student academic and demographic information
                    to generate an AI prediction.
                  </p>

                  <button
                    type="button"
                    className="primary-button"
                    onClick={() => navigateTo("prediction")}
                  >
                    Start Prediction
                    <ArrowUpRight size={18} />
                  </button>
                </div>
              </div>

              {/* MODEL INFORMATION */}
              <div className="panel activity-panel">
                <h3>Model Information</h3>

                <p className="panel-description">
                  Current prediction engine
                </p>

                <div className="model-info">
                  <BrainCircuit size={22} />

                  <div>
                    <strong>Random Forest</strong>
                    <span>Classification Model</span>
                  </div>
                </div>

                <div className="info-row">
                  <span>Input Features</span>
                  <strong>36</strong>
                </div>

                <div className="info-row">
                  <span>Output Classes</span>
                  <strong>3</strong>
                </div>

                <div className="info-row">
                  <span>API Endpoint</span>
                  <strong>/api/predict</strong>
                </div>

                <div className="api-status">
                  <span></span>
                  Ready for integration
                </div>
              </div>
            </section>
          </>
        )}

        <footer>
          © 2026 DropoutShield AI · Intelligent Student Outcome Analytics
        </footer>
      </main>

      {/* MOBILE NAVIGATION */}
      {mobileBottomNav}
    </div>
  );
}

export default App;
