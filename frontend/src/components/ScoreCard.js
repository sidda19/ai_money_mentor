// ============================================================
// src/components/ScoreCard.js — Animated financial health score
// ============================================================

import React, { useEffect, useState } from 'react';
import styles from './ScoreCard.module.css';

function getScoreMeta(score) {
  if (score >= 80) return { label: 'Excellent',  color: '#2dd4a0', bg: 'rgba(45,212,160,0.1)'  };
  if (score >= 60) return { label: 'Good',        color: '#f5c842', bg: 'rgba(245,200,66,0.1)'  };
  if (score >= 40) return { label: 'Fair',        color: '#f5a742', bg: 'rgba(245,167,66,0.1)'  };
  return                   { label: 'Needs Work', color: '#f56565', bg: 'rgba(245,101,101,0.1)' };
}

export default function ScoreCard({ score, riskLevel, monthlySavings }) {
  const [displayScore, setDisplayScore] = useState(0);
  const meta = getScoreMeta(score);

  // ── Animate score counter ────────────────────────────────
  useEffect(() => {
    let start = 0;
    const duration = 1200;
    const step     = 16;
    const increment = score / (duration / step);

    const timer = setInterval(() => {
      start += increment;
      if (start >= score) {
        setDisplayScore(score);
        clearInterval(timer);
      } else {
        setDisplayScore(Math.floor(start));
      }
    }, step);

    return () => clearInterval(timer);
  }, [score]);

  // ── SVG arc calculation ──────────────────────────────────
  const radius    = 70;
  const cx        = 90;
  const cy        = 90;
  const fullArc   = Math.PI * radius;            // half-circle arc length
  const progress  = (displayScore / 100) * fullArc;
  const offset    = fullArc - progress;

  return (
    <div className={styles.card} style={{ '--score-color': meta.color }}>
      <div className={styles.header}>
        <h3 className={styles.title}>Financial Health</h3>
        <span className={styles.badge} style={{ background: meta.bg, color: meta.color }}>
          {meta.label}
        </span>
      </div>

      {/* ── Semicircle gauge ─────────────────────────────── */}
      <div className={styles.gaugeWrap}>
        <svg viewBox="0 0 180 100" className={styles.gaugeSvg} aria-hidden="true">
          {/* Background track */}
          <path
            d="M 20 90 A 70 70 0 0 1 160 90"
            fill="none"
            stroke="rgba(255,255,255,0.05)"
            strokeWidth="10"
            strokeLinecap="round"
          />
          {/* Progress arc */}
          <path
            d="M 20 90 A 70 70 0 0 1 160 90"
            fill="none"
            stroke={meta.color}
            strokeWidth="10"
            strokeLinecap="round"
            strokeDasharray={`${fullArc} ${fullArc}`}
            strokeDashoffset={offset}
            style={{ transition: 'stroke-dashoffset 0.05s linear', filter: `drop-shadow(0 0 6px ${meta.color}60)` }}
          />
          {/* Center score */}
          <text
            x={cx} y={cy - 4}
            textAnchor="middle"
            fill={meta.color}
            fontSize="30"
            fontWeight="700"
            fontFamily="'Playfair Display', serif"
          >
            {displayScore}
          </text>
          <text
            x={cx} y={cy + 16}
            textAnchor="middle"
            fill="rgba(255,255,255,0.3)"
            fontSize="11"
            fontFamily="'DM Sans', sans-serif"
          >
            out of 100
          </text>
          {/* Min / max labels */}
          <text x="18" y="108" fill="rgba(255,255,255,0.2)" fontSize="9" fontFamily="'DM Sans', sans-serif">0</text>
          <text x="155" y="108" fill="rgba(255,255,255,0.2)" fontSize="9" fontFamily="'DM Sans', sans-serif">100</text>
        </svg>
      </div>

      {/* ── Supporting metrics ───────────────────────────── */}
      <div className={styles.metrics}>
        <div className={styles.metric}>
          <span className={styles.metricLabel}>Risk Profile</span>
          <span
            className={styles.metricValue}
            style={{ color: riskLevel === 'High' ? '#f56565' : riskLevel === 'Low' ? '#2dd4a0' : '#f5c842' }}
          >
            {riskLevel}
          </span>
        </div>
        <div className={styles.metricDivider} />
        <div className={styles.metric}>
          <span className={styles.metricLabel}>Investable / Month</span>
          <span className={styles.metricValue} style={{ color: '#2dd4a0' }}>
            ₹{Number(monthlySavings).toLocaleString('en-IN')}
          </span>
        </div>
      </div>

      {/* ── Score progress bar segments ──────────────────── */}
      <div className={styles.segments}>
        {[
          { label: 'Savings Ratio',   fill: score >= 40 },
          { label: 'Emergency Fund',  fill: score >= 55 },
          { label: 'Invest Ready',    fill: score >= 70 },
          { label: 'Age Advantage',   fill: score >= 85 },
        ].map((seg, i) => (
          <div key={i} className={styles.seg}>
            <div className={`${styles.segBar} ${seg.fill ? styles.segFilled : ''}`}
                 style={seg.fill ? { background: meta.color } : {}} />
            <span className={styles.segLabel}>{seg.label}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
