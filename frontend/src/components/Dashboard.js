// ============================================================
// src/components/Dashboard.js — Master results dashboard
// Composes all sub-cards into the final results layout
// ============================================================

import React from 'react';
import ScoreCard          from './ScoreCard';
import RecommendationCard from './RecommendationCard';
import styles             from './Dashboard.module.css';
import DecisionSimulator from "./DecisionSimulator";
import GrowthChart from "./GrowthChart";

export default function Dashboard({ plan, userInputs }) {
  const {
    health_score,
    monthly_savings,
    sip,
    risk_level,
    allocation,
    projection,
    tax_savings,
    explanation,
    warnings,
  } = plan;

  return (
    <div className={styles.container}>

      {/* ── Page heading ─────────────────────────────────── */}
      <div className={styles.pageHeader}>
        <div>
          <h1 className={styles.pageTitle}>Your Financial Plan</h1>
          <p className={styles.pageSubtitle}>
            Based on your ₹{Number(userInputs?.salary || 0).toLocaleString('en-IN')}/month salary
            and a <strong>{userInputs?.goal?.charAt(0).toUpperCase() + userInputs?.goal?.slice(1)}</strong> goal
          </p>
        </div>
        <div className={styles.profileChip}>
          <span className={styles.chipIcon}>👤</span>
          Age {userInputs?.age} · {risk_level} risk
        </div>
      </div>

      {/* ── Top row: Score + Investment Plan ─────────────── */}
      <div className={styles.topGrid}>
        <ScoreCard
          score={health_score}
          riskLevel={risk_level}
          monthlySavings={monthly_savings}
        />
        <RecommendationCard plan={{ sip, monthly_savings, allocation, projection }} />
      </div>

      {/* ── AI Explanation ───────────────────────────────── */}
      <div className={styles.explanationCard}>
        <div className={styles.explanationHeader}>
          <span className={styles.aiIcon}>✦</span>
          <h3 className={styles.explanationTitle}>AI Advisor Summary</h3>
        </div>
        <p className={styles.explanationText}>{explanation}</p>
      </div>

      {/* ── Behavior Tag ───────────────────────── */}
      <div style={{
        background: "#1c2536",
        padding: "15px",
        borderRadius: "12px",
        marginTop: "15px"
      }}>
        <p>
          🧠 <strong>You are a {risk_level} Risk Investor</strong>
        </p>
      </div>
      {/* ── Warnings Section ───────────────────────────── */}
      {warnings && warnings.length > 0 && (
        <div style={{
          background: "#2a1f1f",
          color: "#ff4d4d",
          padding: "15px",
          borderRadius: "12px",
          marginTop: "20px"
        }}>
          <h3>⚠️ Financial Warnings</h3>
          <ul>
            {warnings.map((w, index) => (
              <li key={index}>{w}</li>
            ))}
          </ul>
        </div>)
      }
      {/* ── Bottom row: Tax Suggestions ──────────────────── */}
      <div className={styles.taxCard}>
        <div className={styles.taxHeader}>
          <h3 className={styles.taxTitle}>Tax Saving Opportunities</h3>
          <span className={styles.taxBadge}>
            Save up to ₹{estimateTaxSaving(Number(userInputs?.salary || 0) * 12).toLocaleString('en-IN')} / year
          </span>
        </div>

        <div className={styles.taxList}>
          {tax_savings.map((tip, i) => {
            const [section, ...rest] = tip.split(':');
            return (
              <div key={i} className={styles.taxItem}>
                <div className={styles.taxItemLeft}>
                  <span className={styles.taxNum}>{String(i + 1).padStart(2, '0')}</span>
                  <div className={styles.taxItemBody}>
                    <span className={styles.taxSection}>{section}</span>
                    <span className={styles.taxDetail}>{rest.join(':').trim()}</span>
                  </div>
                </div>
                <div className={styles.taxIcon}>🧾</div>
              </div>
            );
          })}
        </div>
      </div>

      {/* ── Decision Simulator ───────────────────────── */}
      <DecisionSimulator userInputs={userInputs} />

      <GrowthChart monthlySavings={monthly_savings} />

      {/* ── Comparison Insight ───────────────────────── */}
      <div style={{
        background: "#1f2a40",
        padding: "20px",
        borderRadius: "16px",
        marginTop: "20px"
      }}>
        <h3>📊 Investment Impact</h3>
        <p>
          Without investing: <strong>₹{(monthly_savings * 12 * 2).toLocaleString("en-IN")}</strong>
        </p>
        <p>
          With investing: <strong>₹{(projection?.ten_year || 0).toLocaleString("en-IN")}</strong>
        </p>
      </div>

      {/* ── Call to Action ───────────────────────── */}
      <div style={{
        background: "#2a3f5f",
        padding: "20px",
        borderRadius: "16px",
        marginTop: "25px",
        textAlign: "center"
      }}>
        <h3>🚀 Take Action Now</h3>
        <p>Start investing ₹{Number(sip).toLocaleString("en-IN")} per month</p>
        <p>
          👉 Use platforms like <strong>Groww</strong> or <strong>Zerodha</strong>
        </p>
      </div>

      {/* ── Quick action footer ──────────────────────────── */}
      <div className={styles.footerRow}>
        <div className={styles.footerCard}>
          <span className={styles.footerIcon}>📱</span>
          <div>
            <p className={styles.footerCardTitle}>Start your SIP today</p>
            <p className={styles.footerCardDesc}>Open Zerodha, Groww, or Coin to invest ₹{Number(sip).toLocaleString('en-IN')}/month</p>
          </div>
        </div>
        <div className={styles.footerCard}>
          <span className={styles.footerIcon}>🧾</span>
          <div>
            <p className={styles.footerCardTitle}>File returns smarter</p>
            <p className={styles.footerCardDesc}>Use ClearTax or myITreturn to claim your 80C deductions</p>
          </div>
        </div>
        <div className={styles.footerCard}>
          <span className={styles.footerIcon}>🏦</span>
          <div>
            <p className={styles.footerCardTitle}>Open NPS account</p>
            <p className={styles.footerCardDesc}>eNPS portal — extra ₹50K deduction under 80CCD(1B)</p>
          </div>
        </div>
      </div>

    </div>
  );
}

// Rough tax saving estimate for the badge
function estimateTaxSaving(annualSalary) {
  if (annualSalary > 1_000_000) return 70_000;
  if (annualSalary > 600_000)   return 46_800;
  if (annualSalary > 300_000)   return 15_000;
  return 0;
}
