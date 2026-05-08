// frontend/js/dashboard.js
// Reads the API result stored in localStorage by form.js,
// then builds the entire dashboard: score cards, charts, barriers, tips.
//
// No server calls here — everything comes from localStorage.

// ── LOAD DATA ─────────────────────────────────────────────────────────────────
const raw = localStorage.getItem('nutriResult');

if (!raw) {
  // If someone visits dashboard directly without submitting the form
  alert('No results found. Please fill in the form first.');
  window.location.href = 'index.html';
}

const { user, scores, tips } = JSON.parse(raw);

// ── OVERALL RISK CARD ─────────────────────────────────────────────────────────
document.getElementById('dashName').textContent   = `${user.name}'s Nutrition Report`;
document.getElementById('overallScore').textContent = scores.overall;

// Color the ring and badge dynamically
const ring  = document.getElementById('scoreRing');
const badge = document.getElementById('riskBadge');
const card  = document.getElementById('riskCard');

ring.style.setProperty('--ring-color', scores.risk_color);
ring.style.borderColor  = scores.risk_color;
ring.style.boxShadow    = `0 0 30px ${scores.risk_color}44`;
card.style.borderColor  = scores.risk_color;

badge.textContent        = scores.risk_label;
badge.style.background   = scores.risk_color + '22';
badge.style.color        = scores.risk_color;
badge.style.borderColor  = scores.risk_color;

// Risk description text
const descriptions = {
  "Low Risk":      "Great job! Your nutrition habits are mostly on track. Keep it up! 🌟",
  "Moderate Risk": "You have some areas to improve. Small consistent changes will make a big difference. 💪",
  "High Risk":     "Your nutrition habits need attention. Several barriers are affecting your health. ⚠️",
  "Critical Risk": "Your diet is at serious risk. Let's work on this together — small steps matter! 🆘"
};
document.getElementById('riskDesc').textContent = descriptions[scores.risk_label] || "";


// ── BARRIERS ──────────────────────────────────────────────────────────────────
if (scores.barriers && scores.barriers.length > 0) {
  const card = document.getElementById('barriersCard');
  const tags  = document.getElementById('barrierTags');
  card.style.display = 'block';
  scores.barriers.forEach(b => {
    const span = document.createElement('span');
    span.className   = 'barrier-tag';
    span.textContent = b;
    tags.appendChild(span);
  });
}


// ── TIPS ──────────────────────────────────────────────────────────────────────
const tipsList = document.getElementById('tipsList');
tips.forEach((tip, i) => {
  tipsList.innerHTML += `
    <div class="tip-item">
      <div class="tip-num">${i + 1}</div>
      <p>${tip}</p>
    </div>`;
});


// ── SCORE ROWS (progress bars) ────────────────────────────────────────────────
const scoreRows = document.getElementById('scoreRows');
const dimensions = [
  { label: '🥗 Diet Quality',     key: 'diet_quality' },
  { label: '🏃 Lifestyle',        key: 'lifestyle' },
  { label: '🛒 Accessibility',    key: 'accessibility' },
  { label: '💭 Emotional Eating', key: 'emotional_eating' },
  { label: '💧 Hydration',        key: 'hydration' },
];

dimensions.forEach(dim => {
  const val   = scores[dim.key];
  const color = getColor(val);
  scoreRows.innerHTML += `
    <div class="score-row">
      <span class="score-name">${dim.label}</span>
      <div class="score-bar-wrap">
        <div class="score-bar" style="width:${val}%; background:${color};"></div>
      </div>
      <span class="score-num">${val}/100</span>
    </div>`;
});


// ── RADAR CHART ───────────────────────────────────────────────────────────────
new Chart(document.getElementById('radarChart').getContext('2d'), {
  type: 'radar',
  data: {
    labels: ['Diet Quality', 'Lifestyle', 'Accessibility', 'Emotional Eating', 'Hydration'],
    datasets: [{
      label: 'Risk Score',
      data: [
        scores.diet_quality,
        scores.lifestyle,
        scores.accessibility,
        scores.emotional_eating,
        scores.hydration
      ],
      backgroundColor: 'rgba(249,115,22,0.15)',
      borderColor: '#f97316',
      pointBackgroundColor: '#f97316',
      pointBorderColor: '#fff',
      pointRadius: 5,
      borderWidth: 2
    }]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    scales: {
      r: {
        min: 0, max: 100,
        ticks: { display: false },
        grid: { color: 'rgba(255,255,255,0.1)' },
        pointLabels: { color: '#8b949e', font: { size: 11, family: 'DM Sans' } }
      }
    },
    plugins: { legend: { display: false } }
  }
});


// ── BAR CHART ─────────────────────────────────────────────────────────────────
const barValues = [
  scores.diet_quality,
  scores.lifestyle,
  scores.accessibility,
  scores.emotional_eating,
  scores.hydration
];

new Chart(document.getElementById('barChart').getContext('2d'), {
  type: 'bar',
  data: {
    labels: ['Diet Quality', 'Lifestyle', 'Accessibility', 'Emotional', 'Hydration'],
    datasets: [{
      data: barValues,
      backgroundColor: barValues.map(getColor),
      borderRadius: 6,
      borderSkipped: false
    }]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    indexAxis: 'y',
    scales: {
      x: { min: 0, max: 100, grid: { color: 'rgba(255,255,255,0.06)' }, ticks: { color: '#8b949e' } },
      y: { grid: { display: false }, ticks: { color: '#8b949e' } }
    },
    plugins: {
      legend: { display: false },
      tooltip: { callbacks: { label: (ctx) => ` Risk: ${ctx.raw}/100` } }
    }
  }
});


// ── HELPER ────────────────────────────────────────────────────────────────────
function getColor(val) {
  if (val < 30) return '#3fb950';   // green
  if (val < 55) return '#f59e0b';   // yellow
  if (val < 75) return '#f97316';   // orange
  return '#ef4444';                  // red
}
