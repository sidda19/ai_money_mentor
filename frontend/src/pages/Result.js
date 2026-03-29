// ============================================================
// src/pages/Result.js — Full dashboard page
// Receives plan data via router location.state
// ============================================================

import React from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import Dashboard from '../components/Dashboard';
import styles    from './Result.module.css';

export default function Result() {
  const location = useLocation();
  const navigate  = useNavigate();

  // Plan data is passed from InputForm via navigate(state)
  const { plan, userInputs } = location.state || {};

  // Guard: if someone navigates here directly with no data
  if (!plan) {
    return (
      <div className={styles.errorPage}>
        <p>No plan data found.</p>
        <button className={styles.goBackBtn} onClick={() => navigate('/')}>
          ← Go Back
        </button>
      </div>
    );
  }

  return (
    <div className={styles.page}>
      {/* ── Decorative background ──────────────────────── */}
      <div className={styles.orb1} />
      <div className={styles.orb2} />

      {/* ── Top nav bar ────────────────────────────────── */}
      <header className={styles.header}>
        <div className={styles.logo}>
          <span className={styles.logoIcon}>₹</span>
          <span>AI Money Mentor</span>
        </div>
        <button
          className={styles.newPlanBtn}
          onClick={() => navigate('/')}
        >
          ← New Plan
        </button>
      </header>

      {/* ── Dashboard component ────────────────────────── */}
      <main className={styles.main}>
        <Dashboard plan={plan} userInputs={userInputs} />
      </main>
    </div>
  );
}
