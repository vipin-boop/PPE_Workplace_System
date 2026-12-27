import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer
} from "recharts";
import { useEffect, useState } from "react";
import API from "../api/api";
import "../styles/Dashboard.css";

export default function Analytics() {
  const [data, setData] = useState([]);

  useEffect(() => {
    API.get("/analytics/by-type").then(res => {
      setData(
        res.data.map(v => ({
          name: v.type,
          count: v.count
        }))
      );
    });
  }, []);

  return (
    <div className="card">
      

      <div
  style={{
    width: "100%",
    height: 320,
    background: "#ffffff",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
  }}
>
  <ResponsiveContainer>
    <BarChart
      data={data}
      margin={{ top: 10, right: 20, left: 0, bottom: 5 }}
    >
      <CartesianGrid stroke="#e5e7eb" strokeDasharray="4 4" />
      
      <XAxis
        dataKey="name"
        tick={{ fontSize: 13, fill: "#475569" }}
        axisLine={{ stroke: "#cbd5e1" }}
        tickLine={false}
      />
      
      <YAxis
        allowDecimals={false}
        tick={{ fontSize: 13, fill: "#475569" }}
        axisLine={{ stroke: "#cbd5e1" }}
        tickLine={false}
      />

      <Tooltip
        contentStyle={{
          backgroundColor: "#ffffff",
          borderRadius: "8px",
          border: "1px solid #e2e8f0",
          boxShadow: "0 6px 16px rgba(0,0,0,0.1)",
        }}
        cursor={{ fill: "rgba(37, 99, 235, 0.08)" }}
      />

      <Bar
        dataKey="count"
        fill="#3b82f6"
        radius={[6, 6, 0, 0]}
      />
    </BarChart>
  </ResponsiveContainer>
</div>
    </div>
  );
}
