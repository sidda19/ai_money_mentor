import React from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip } from "recharts";

export default function GrowthChart({ monthlySavings }) {

  // simple growth calculation
  const data = [
    { year: 1, value: monthlySavings * 12 },
    { year: 5, value: monthlySavings * 12 * 5 * 1.5 },
    { year: 10, value: monthlySavings * 12 * 10 * 2.5 },
  ];

  return (
    <div style={{
      background: "#1c2536",
      padding: "20px",
      borderRadius: "16px",
      marginTop: "25px"
    }}>
      <h3>📈 Wealth Growth Projection</h3>

      <LineChart width={600} height={300} data={data}>
        <XAxis dataKey="year" label={{ value: "Years", position: "insideBottom" }} />
        <YAxis tickFormatter={(value) => `₹${value / 1000}K`} />
        <Tooltip formatter={(value) => `₹${value.toLocaleString("en-IN")}`} />
        <Line type="monotone" dataKey="value" stroke="#4CAF50" />
      </LineChart>
    </div>
  );
}