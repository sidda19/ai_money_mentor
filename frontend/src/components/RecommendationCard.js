// ============================================================
// src/components/RecommendationCard.js
// Shows SIP, asset allocation, and future projections
// ============================================================

import React from 'react';
import styles from './RecommendationCard.module.css';

// Map allocation keys to display colours
const ALLOC_COLORS = [
  '#f5c842',   // gold
  '#2dd4a0',   // green
  '#4fa3f7',   // blue
  '#c084fc',   // purple
];

export default function RecommendationCard({ plan }) {
  const { sip, monthly_savings, allocation, projection } = plan;

  // Build allocation entries with colours
  const allocEntries = Object.entries(allocation).map(([key, pct], i) => ({
    key,
    pct,
    color: ALLOC_COLORS[i % ALLOC_COLORS.length],
    value: parseInt(pct),   // numeric percent for the bar
  }));

  return (
    <div className={styles.card}>
      <h3 className={styles.title}>Investment Plan</h3>

      {/* ── Top metrics ──────────────────────────────────── */}
      <div className={styles.topMetrics}>
        <div className={styles.metric}>
          <span className={styles.metricLabel}>Monthly SIP</span>
          <span className={styles.metricValue} style={{ color: '#f5c842' }}>
            ₹{Number(sip).toLocaleString('en-IN')}
          </span>
          <span className={styles.metricNote}>Systematic Investment Plan</span>
        </div>
        <div className={styles.metricDivider} />
        <div className={styles.metric}>
          <span className={styles.metricLabel}>Total to Invest</span>
          <span className={styles.metricValue} style={{ color: '#2dd4a0' }}>
            ₹{Number(monthly_savings).toLocaleString('en-IN')}
          </span>
          <span className={styles.metricNote}>Per month (70% of surplus)</span>
        </div>
      </div>

      {/* ── Asset allocation ─────────────────────────────── */}
      <div className={styles.section}>
        <h4 className={styles.sectionTitle}>Portfolio Allocation</h4>

        {/* Stacked bar */}
        <div className={styles.stackedBar}>
          {allocEntries.map(a => (
            <div
              key={a.key}
              className={styles.stackSegment}
              style={{ width: `${a.value}%`, background: a.color }}
              title={`${a.key}: ${a.pct}`}
            />
          ))}
        </div>

        {/* Legend */}
        <div className={styles.legend}>
          {allocEntries.map(a => (
            <div key={a.key} className={styles.legendItem}>
              <span className={styles.legendDot} style={{ background: a.color }} />
              <span className={styles.legendKey}>{a.key}</span>
              <span className={styles.legendPct} style={{ color: a.color }}>{a.pct}</span>
            </div>
          ))}
        </div>
      </div>

      {/* ── Projection cards ─────────────────────────────── */}
      <div className={styles.section}>
        <h4 className={styles.sectionTitle}>Wealth Projection (12% p.a.)</h4>
        <div className={styles.projGrid}>
          <div className={styles.projCard}>
            <span className={styles.projYear}>5 Years</span>
            <span className={styles.projAmount}>{projection['5_years']}</span>
          </div>
          <div className={`${styles.projCard} ${styles.projCardHighlight}`}>
            <span className={styles.projYear}>10 Years</span>
            <span className={styles.projAmount} style={{ color: '#f5c842' }}>
              {projection['10_years']}
            </span>
          </div>
        </div>

        <div className={styles.goalEta}>
          <span className={styles.etaIcon}>🎯</span>
          <div>
            <span className={styles.etaLabel}>Goal target: </span>
            <strong>{projection['goal_target']}</strong>
            <span className={styles.etaTime}> — achievable in {projection['goal_eta']}</span>
          </div>
        </div>
      </div>
    </div>
  );
}
