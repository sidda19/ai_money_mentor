// ============================================================
// src/services/api.js — Centralised API communication layer
// All fetch calls to the Flask backend go through here.
// ============================================================

const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

/**
 * POST /api/plan
 * Sends the user's financial profile and receives a full plan.
 *
 * @param {Object} formData - { age, salary, expenses, savings, goal }
 * @returns {Promise<Object>} - plan response from backend
 */
export async function generatePlan(formData) {
  const response = await fetch(`${BASE_URL}/plan`, {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({
      age:      Number(formData.age),
      salary:   Number(formData.salary),
      expenses: Number(formData.expenses),
      savings:  Number(formData.savings),
      goal:     formData.goal,
    }),
  });

  if (!response.ok) {
    const err = await response.json().catch(() => ({}));
    throw new Error(err.error || `Server error: ${response.status}`);
  }

  return response.json();
}

/**
 * GET /api/sample
 * Fetches a hardcoded demo plan — useful for UI testing.
 *
 * @returns {Promise<Object>} - sample plan response
 */
export async function getSamplePlan() {
  const response = await fetch(`${BASE_URL}/sample`);

  if (!response.ok) {
    throw new Error(`Server error: ${response.status}`);
  }

  return response.json();
}
