import { useEffect, useState, useRef } from "react";
import API from "../api/api";

export default function ViolationsTable() {
  const [data, setData] = useState([]);
  const prevCountRef = useRef(0); // To track previous number of violations

  // Fetch all violations from backend
  const fetchViolations = async () => {
    try {
      const res = await API.get("/api/violations");

      // Check if new violations appeared
      if (res.data.length > prevCountRef.current) {
        alert("⚠️ New PPE violation detected!");

        // Play sound notification
        const audio = new Audio("/sounds/alert.mp3"); // Add alert.mp3 in public/sounds/
        audio.play().catch((err) => console.log("Audio play error:", err));
      }

      prevCountRef.current = res.data.length;
      setData(res.data);
    } catch (err) {
      console.error("Error fetching violations:", err);
    }
  };

  useEffect(() => {
    // Initial fetch
    fetchViolations();

    // Poll every 5 seconds
    const intervalId = setInterval(fetchViolations, 5000);
    return () => clearInterval(intervalId); // cleanup on unmount
  }, []);

  // Delete a single violation
  // Delete all violations
  const deleteAllViolations = async () => {
    try {
      await API.delete("/api/violations/");
      setData([]);
    } catch (err) {
      console.error("Error deleting all violations:", err);
    }
  };

  return (
    <div>
      <h2>PPE Violations</h2>
      <div style={{ marginBottom: "10px" }}>
        <button
          onClick={deleteAllViolations}
          style={{
            padding: "6px 12px",
            backgroundColor: "#e74c3c",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
          }}
        >
          Clear All Violations
        </button>
      </div>
      <table border="1" cellPadding="8" cellSpacing="0">
        <thead>
          <tr>
            <th>Employee</th>
            <th>Violation</th>
            <th>Time</th>
            <th>Image</th>
          </tr>
        </thead>
        <tbody>
          {data.map((v, i) => (
            <tr key={i}>
              <td>{v.employee_id}</td>
              <td>{v.violation_type}</td>
              <td>{v.timestamp}</td>
              <td>
                <img
                  src={`http://localhost:8000${v.image_path}`}
                  alt="violation"
                  style={{
                    width: "80px",
                    height: "60px",
                    objectFit: "cover",
                    borderRadius: "6px",
                  }}
                />
              </td>
              
            </tr>
          ))}
          {data.length === 0 && (
            <tr>
              <td colSpan="5" style={{ textAlign: "center" }}>
                No violations found.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}