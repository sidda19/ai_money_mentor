// ============================================================
// src/pages/Home.js — Landing page with InputForm
// ============================================================

import React, { useState } from 'react';
import InputForm from '../components/InputForm';
import styles    from './Home.module.css';

export default function Home() {
  const [started, setStarted] = useState(false);

  return (
    <div className={styles.page}>
      {/* ── Decorative background orbs ─────────────────── */}
      <div className={styles.orb1} />
      <div className={styles.orb2} />
      <div className={styles.orb3} />

      {!started ? (
        /* ── Hero section ──────────────────────────────── */
        <div className={styles.hero}>
          <div className={styles.badge}>
            <span className={styles.badgeDot} />
            AI-Powered · Made for India
          </div>

          <h1 className={styles.title}>
            Your Money,<br />
            <span className={styles.titleAccent}>Smarter.</span>
          </h1>

          <p className={styles.subtitle}>
            Get a personalised financial plan in 60 seconds — health score,
            SIP recommendations, tax savings, and a 10-year wealth projection.
          </p>

          <div className={styles.stats}>
            <div className={styles.stat}>
              <span className={styles.statNum}>₹18L+</span>
              <span className={styles.statLabel}>Avg. projected wealth</span>
            </div>
            <div className={styles.statDivider} />
            <div className={styles.stat}>
              <span className={styles.statNum}>46,800</span>
              <span className={styles.statLabel}>Tax saved under 80C</span>
            </div>
            <div className={styles.statDivider} />
            <div className={styles.stat}>
              <span className={styles.statNum}>60s</span>
              <span className={styles.statLabel}>To your full plan</span>
            </div>
          </div>

          <button
            className={styles.ctaBtn}
            onClick={() => setStarted(true)}
          >
            Start Planning
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
              <path d="M5 12h14M12 5l7 7-7 7"/>
            </svg>
          </button>

          <p className={styles.disclaimer}>
            No signup required · All calculations are private
          </p>
        </div>
      ) : (
        /* ── Input form section ────────────────────────── */
        <div className={styles.formSection}>
          <button
            className={styles.backBtn}
            onClick={() => setStarted(false)}
          >
            ← Back
          </button>
          <InputForm />
        </div>
      )}
    </div>
  );
}
