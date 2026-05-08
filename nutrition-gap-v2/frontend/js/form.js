// frontend/js/form.js
// Handles the input form: reads values, calls backend API, saves result, navigates to dashboard.
//
// HOW IT WORKS:
//   1. User fills form and clicks submit
//   2. This file reads all form values into a JS object
//   3. Sends POST request to backend API at localhost:5000/analyze
//   4. Saves the API response to localStorage
//   5. Redirects to dashboard.html which reads from localStorage

// ── CONFIG ───────────────────────────────────────────────────────────────────
// Change this if your backend runs on a different port
const API_BASE = "http://localhost:5000";

// ── TOGGLE BUTTON STATE ───────────────────────────────────────────────────────
// Each toggle group stores its current value here
const toggleValues = {
  skips_breakfast:      "no",
  budget:               "medium",
  cooking_time:         "sometimes",
  emotional_eating:     "sometimes",
  cultural_food_access: "yes"
};

// Wire up toggle buttons — clicking one updates toggleValues and highlights the button
document.querySelectorAll('.toggle-options').forEach(group => {
  group.querySelectorAll('.toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      // Remove active from all buttons in this group
      group.querySelectorAll('.toggle-btn').forEach(b => b.classList.remove('active'));
      // Mark this button active
      btn.classList.add('active');
      // Save value
      toggleValues[group.dataset.field] = btn.dataset.value;
    });
  });
});


// ── FORM SUBMIT ───────────────────────────────────────────────────────────────
document.getElementById('nutritionForm').addEventListener('submit', async (e) => {
  e.preventDefault();   // Stop normal form submission

  // Show loading spinner
  setLoading(true);
  hideError();

  // Read all input values from the form
  const payload = {
    name:                 document.getElementById('name').value.trim() || "User",
    age:                  document.getElementById('age').value,
    meals_per_day:        document.getElementById('meals_per_day').value,
    veggies_per_day:      document.getElementById('veggies_per_day').value,
    junk_food_per_week:   document.getElementById('junk_food_per_week').value,
    water_glasses:        document.getElementById('water_glasses').value,
    sleep_hours:          document.getElementById('sleep_hours').value,
    stress_level:         document.getElementById('stress_level').value,
    exercise_days:        document.getElementById('exercise_days').value,
    // Toggle values come from our state object (not from hidden inputs)
    ...toggleValues
  };

  try {
    // Send POST request to backend
    const response = await fetch(`${API_BASE}/analyze`, {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(payload)
    });

    if (!response.ok) {
      throw new Error(`Server returned ${response.status}`);
    }

    const data = await response.json();

    // Save the full API response to localStorage so dashboard can read it
    localStorage.setItem('nutriResult', JSON.stringify(data));

    // Navigate to dashboard
    window.location.href = 'dashboard.html';

  } catch (err) {
    // Show a friendly error — most likely the backend isn't running
    showError(
      `⚠️ Could not connect to the backend. Make sure the Flask server is running at ${API_BASE}. (Error: ${err.message})`
    );
    setLoading(false);
  }
});


// ── HELPERS ───────────────────────────────────────────────────────────────────
function setLoading(on) {
  document.getElementById('btnText').textContent = on ? 'Analyzing…' : 'Analyze My Nutrition Risk';
  document.getElementById('btnArrow').style.display   = on ? 'none'   : 'inline';
  document.getElementById('btnSpinner').style.display = on ? 'inline' : 'none';
  document.getElementById('submitBtn').disabled       = on;
}

function showError(msg) {
  const box = document.getElementById('errorMsg');
  box.textContent = msg;
  box.style.display = 'block';
}

function hideError() {
  document.getElementById('errorMsg').style.display = 'none';
}
