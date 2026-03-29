// ============================================================
// src/components/InputForm.js — Financial profile input form
// Validates inputs, calls the API, and navigates to Result page
// ============================================================

import React, { useState } from 'react';
import { useNavigate }      from 'react-router-dom';
import { generatePlan, getSamplePlan } from '../services/api';
import styles from './InputForm.module.css';

const GOALS = [
  { value: 'house',      label: '🏠 Buy a House',     desc: '~₹50L corpus' },
  { value: 'retirement', label: '🌅 Retirement',       desc: '~₹1Cr corpus' },
  { value: 'car',        label: '🚗 Buy a Car',        desc: '~₹8L corpus'  },
  { value: 'education',  label: '🎓 Higher Education', desc: '~₹20L corpus' },
  { value: 'emergency',  label: '🛡️ Emergency Fund',   desc: '~₹3L corpus'  },
];

const INITIAL_STATE = {
  age:      '',
  salary:   '',
  expenses: '',
  savings:  '',
  goal:     '',
};

export default function InputForm() {
  const navigate = useNavigate();

  const [form,     setForm]     = useState(INITIAL_STATE);
  const [errors,   setErrors]   = useState({});
  const [loading,  setLoading]  = useState(false);
  const [apiError, setApiError] = useState('');

  // ── Input change handler ─────────────────────────────────
  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm(prev => ({ ...prev, [name]: value }));
    // Clear field-level error on change
    if (errors[name]) setErrors(prev => ({ ...prev, [name]: '' }));
  };

  // ── Client-side validation ───────────────────────────────
  const validate = () => {
    const e = {};
    if (!form.age || form.age < 18 || form.age > 80)
      e.age = 'Enter a valid age (18–80)';
    if (!form.salary || form.salary < 1000)
      e.salary = 'Salary must be at least ₹1,000';
    if (form.expenses === '' || Number(form.expenses) < 0)
      e.expenses = 'Enter your monthly expenses';
    if (Number(form.expenses) >= Number(form.salary))
      e.expenses = 'Expenses must be less than salary';
    if (form.savings === '' || Number(form.savings) < 0)
      e.savings = 'Enter your current savings (can be 0)';
    if (!form.goal)
      e.goal = 'Please select a financial goal';
    return e;
  };

  // ── Form submit → API call → navigate ───────────────────
  const handleSubmit = async (e) => {
    e.preventDefault();
    setApiError('');

    const validationErrors = validate();
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    setLoading(true);
    try {
      const plan = await generatePlan(form);
      navigate('/result', { state: { plan, userInputs: form } });
    } catch (err) {
      setApiError(err.message || 'Something went wrong. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // ── Load demo data without backend ──────────────────────
  const handleDemo = async () => {
    setApiError('');
    setLoading(true);
    try {
      const plan = await getSamplePlan();
      navigate('/result', {
        state: {
          plan,
          userInputs: { age: 28, salary: 60000, expenses: 45000, savings: 100000, goal: 'house' },
        },
      });
    } catch (err) {
      // Fallback: use hardcoded mock if backend is offline
      const mockPlan = getMockPlan();
      navigate('/result', {
        state: {
          plan: mockPlan,
          userInputs: { age: 28, salary: 60000, expenses: 45000, savings: 100000, goal: 'house' },
        },
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={styles.card}>
      <div className={styles.cardHeader}>
        <h2 className={styles.title}>Your Financial Profile</h2>
        <p className={styles.subtitle}>Fill in your details — takes under 60 seconds.</p>
      </div>

      <form onSubmit={handleSubmit} className={styles.form} noValidate>

        {/* ── Row 1: Age + Salary ────────────────────────── */}
        <div className={styles.row}>
          <div className={styles.field}>
            <label className={styles.label}>Age <span className={styles.req}>*</span></label>
            <input
              className={`${styles.input} ${errors.age ? styles.inputError : ''}`}
              type="number"
              name="age"
              placeholder="e.g. 28"
              value={form.age}
              onChange={handleChange}
              min="18" max="80"
            />
            {errors.age && <span className={styles.errMsg}>{errors.age}</span>}
          </div>

          <div className={styles.field}>
            <label className={styles.label}>
              Monthly Salary (₹) <span className={styles.req}>*</span>
            </label>
            <input
              className={`${styles.input} ${errors.salary ? styles.inputError : ''}`}
              type="number"
              name="salary"
              placeholder="e.g. 60000"
              value={form.salary}
              onChange={handleChange}
              min="1000"
            />
            {errors.salary && <span className={styles.errMsg}>{errors.salary}</span>}
          </div>
        </div>

        {/* ── Row 2: Expenses + Savings ──────────────────── */}
        <div className={styles.row}>
          <div className={styles.field}>
            <label className={styles.label}>
              Monthly Expenses (₹) <span className={styles.req}>*</span>
            </label>
            <input
              className={`${styles.input} ${errors.expenses ? styles.inputError : ''}`}
              type="number"
              name="expenses"
              placeholder="e.g. 35000"
              value={form.expenses}
              onChange={handleChange}
              min="0"
            />
            {errors.expenses && <span className={styles.errMsg}>{errors.expenses}</span>}
          </div>

          <div className={styles.field}>
            <label className={styles.label}>
              Current Savings (₹) <span className={styles.req}>*</span>
            </label>
            <input
              className={`${styles.input} ${errors.savings ? styles.inputError : ''}`}
              type="number"
              name="savings"
              placeholder="e.g. 100000"
              value={form.savings}
              onChange={handleChange}
              min="0"
            />
            {errors.savings && <span className={styles.errMsg}>{errors.savings}</span>}
          </div>
        </div>

        {/* ── Surplus preview ───────────────────────────── */}
        {form.salary && form.expenses && Number(form.salary) > Number(form.expenses) && (
          <div className={styles.surplusTag}>
            💡 Monthly surplus: <strong>
              ₹{(Number(form.salary) - Number(form.expenses)).toLocaleString('en-IN')}
            </strong>
          </div>
        )}

        {/* ── Goal selector ─────────────────────────────── */}
        <div className={styles.field}>
          <label className={styles.label}>
            Financial Goal <span className={styles.req}>*</span>
          </label>
          <div className={styles.goalGrid}>
            {GOALS.map(g => (
              <button
                key={g.value}
                type="button"
                className={`${styles.goalBtn} ${form.goal === g.value ? styles.goalSelected : ''}`}
                onClick={() => {
                  setForm(prev => ({ ...prev, goal: g.value }));
                  if (errors.goal) setErrors(prev => ({ ...prev, goal: '' }));
                }}
              >
                <span className={styles.goalLabel}>{g.label}</span>
                <span className={styles.goalDesc}>{g.desc}</span>
              </button>
            ))}
          </div>
          {errors.goal && <span className={styles.errMsg}>{errors.goal}</span>}
        </div>

        {/* ── API error ─────────────────────────────────── */}
        {apiError && (
          <div className={styles.apiError}>
            ⚠️ {apiError}
          </div>
        )}

        {/* ── Actions ───────────────────────────────────── */}
        <div className={styles.actions}>
          <button type="submit" className={styles.submitBtn} disabled={loading}>
            {loading ? (
              <><span className={styles.spinner} /> Generating Plan...</>
            ) : (
              <>Generate My Plan →</>
            )}
          </button>

          <button
            type="button"
            className={styles.demoBtn}
            onClick={handleDemo}
            disabled={loading}
          >
            Try Demo
          </button>
        </div>
      </form>
    </div>
  );
}

/* ── Offline mock fallback ─────────────────────────────── */
function getMockPlan() {
  return {
    health_score:    68,
    monthly_savings: 15000,
    sip:             9000,
    allocation: {
      'Equity Mutual Funds': '50%',
      'Debt Funds / PPF':    '25%',
      'Gold / REITs':        '15%',
      'Emergency Buffer':    '10%',
    },
    projection: {
      '5_years':    '₹14.3 Lakhs',
      '10_years':   '₹38.6 Lakhs',
      'goal_target':'₹50.0 Lakhs',
      'goal_eta':   '~12 years 4 months',
    },
    tax_savings: [
      'Section 80C: Invest ₹12,500/month in ELSS or PPF. Save up to ₹46,800 in tax annually.',
      'Section 80D: Get health insurance (₹25,000/year premium). Tax benefit ~₹7,750.',
      'New Tax Regime may suit you if you prefer simplicity — compare both before filing.',
    ],
    risk_level: 'Moderate',
    explanation:
      'You are on a solid financial path — your surplus of ₹15,000/month gives you real room to grow wealth systematically. We recommend starting a SIP of ₹9,000/month in equity mutual funds — this alone can build ₹38.6 Lakhs over the next 10 years through compounding. Based on your age (28) and goal (House), your risk profile is Moderate, so your portfolio is balanced accordingly. Your house goal is achievable in ~12 years — start today and let compounding do the heavy lifting.',
  };
}
