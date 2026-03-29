import React, { useState } from "react";

function DecisionSimulator({ userInputs }) {
  const [cost, setCost] = useState("");
  const [result, setResult] = useState(null);

  const simulate = async () => {
    const res = await fetch("http://127.0.0.1:5000/api/decision", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        salary: userInputs.salary,
        expenses: userInputs.expenses,
        savings: userInputs.savings,
        cost: Number(cost || 0)
      })
    });

    const data = await res.json();
    setResult(data);
  };

  return (
    <div style={{
      background: "#1c2536",
      padding: "20px",
      borderRadius: "16px",
      marginTop: "25px"
    }}>
      <h3 style={{ marginBottom: "10px" }}>⚡ Decision Simulator</h3>

      <input
        value={cost}
        onChange={(e) => setCost(e.target.value)}
        placeholder="Enter expense (e.g. 50000)"
        style={{
          padding: "10px",
          borderRadius: "8px",
          border: "none",
          marginRight: "10px"
        }}
      />

      <button
        onClick={simulate}
        style={{
          padding: "10px 15px",
          borderRadius: "8px",
          background: "#4CAF50",
          color: "white",
          border: "none"
        }}
      >
        Simulate
      </button>

      {result && (
        <div style={{ marginTop: "15px" }}>
          <p><strong>Decision:</strong> {result.decision}</p>
          <p><strong>Savings after:</strong> ₹{result.savings_after}</p>
          <p><strong>Goal delay:</strong> {result.months_delay} months</p>
        </div>
      )}
    </div>
  );
}

export default DecisionSimulator;