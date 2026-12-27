import { useState } from "react";
import API from "../api/api";
import ViolationsTable from "../components/ViolationsTable";
import Analytics from "./Analytics";
import "../styles/Dashboard.css";

export default function Dashboard() {
  const [loading, setLoading] = useState(false);

  const handleRequest = async (url, message) => {
    try {
      setLoading(true);
      await API.post(url);
      alert(message);
    } catch (err) {
      console.error(err);
      alert("Operation failed");
    } finally {
      setLoading(false);
    }
  };

  const startMonitoring = () =>
    handleRequest("/system/start-monitoring", "Monitoring Started");

  const captureFaces = async () => {
    const empId = prompt("Enter Employee ID (example: emp_001)");
    if (!empId) return;
    handleRequest(`/system/capture/${empId}`, "Face Capture Started");
  };

  const generateEmbeddings = () =>
    handleRequest("/system/generate-embeddings", "Embedding Generation Started");

  return (
    <>
      <h1 className="page-title">PPE Violations Dashboard</h1>
      <p className="page-subtitle">
        Real-time monitoring of employee safety compliance
      </p>

      {/* CONTROL PANEL */}
      <div className="card control-panel">
        <h2>System Controls</h2>
        <div className="button-group">
          <button onClick={startMonitoring} disabled={loading}>
            ▶ Start Monitoring
          </button>

          <button onClick={captureFaces} disabled={loading}>
            📷 Capture Faces
          </button>

          <button onClick={generateEmbeddings} disabled={loading}>
            🧠 Generate Embeddings
          </button>
        </div>
      </div>

      {/* VIOLATIONS TABLE */}
      <div className="card">
        <h2>Violation Records</h2>
        <ViolationsTable />
      </div>

      {/* ANALYTICS */}
      <div className="card chart-container">
        <h2>Violations by PPE Type</h2>
        <Analytics />
      </div>
    </>
  );
}
