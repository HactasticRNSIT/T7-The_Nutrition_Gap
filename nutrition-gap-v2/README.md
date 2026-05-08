# 🥗 NutriScan — Segregated Frontend / Backend

```
nutrition-gap-v2/
│
├── backend/                  ← Python team works here
│   ├── app.py                  Flask API server (JSON only)
│   ├── scorer.py               Risk scoring logic
│   ├── ai_advisor.py           Claude API integration
│   ├── requirements.txt
│   └── data/
│       ├── sample_data.json
│       └── barriers.json
│
└── frontend/                 ← Web team works here
    ├── pages/
    │   ├── index.html          Input form
    │   └── dashboard.html      Results dashboard
    ├── css/
    │   └── style.css           All styling
    └── js/
        ├── form.js             Reads form → calls API → stores result
        └── dashboard.js        Reads stored result → renders charts
```

---

## 🚀 Setup

### Backend (Member 1 & 4)

```bash
cd backend
pip install -r requirements.txt

# Optional: add Claude API key for AI tips
export ANTHROPIC_API_KEY="your-key-here"   # Mac/Linux
set ANTHROPIC_API_KEY=your-key-here        # Windows

python app.py
# → Running at http://localhost:5000
```

**Test it immediately (no frontend needed):**
```bash
curl http://localhost:5000/health
# → {"status": "ok"}

curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","age":22,"meals_per_day":2,"veggies_per_day":0,"junk_food_per_week":5,"water_glasses":3,"sleep_hours":5,"stress_level":9,"budget":"low","cooking_time":"never","skips_breakfast":"yes","emotional_eating":"often","cultural_food_access":"no","exercise_days":0}'
```

---

### Frontend (Member 2 & 3)

**Option A — Just open the file (simplest):**
```
Open frontend/pages/index.html directly in your browser
```
> ⚠️ Some browsers block `fetch()` when opening files directly. Use Option B if that happens.

**Option B — Serve with Python (recommended):**
```bash
cd frontend
python -m http.server 8080
# → Open http://localhost:8080/pages/index.html
```

**Option C — VS Code Live Server:**
Right-click `index.html` → "Open with Live Server"

---

## 👥 Who Works on What

| Member | Folder | Task |
|--------|--------|------|
| Member 1 | `backend/app.py`, `backend/scorer.py` | Flask routes + scoring logic |
| Member 2 | `frontend/pages/index.html`, `frontend/css/style.css` | Form UI + styling |
| Member 3 | `frontend/pages/dashboard.html`, `frontend/js/dashboard.js` | Charts + results display |
| Member 4 | `backend/ai_advisor.py` | Claude API integration |
| Member 5 | `backend/data/` | Sample data + test cases |
| Member 6 | `README.md` | Docs + demo prep |

### 🔑 Contract between teams
Backend returns this exact JSON shape — frontend depends on it:
```json
{
  "user":   { "name": "...", "age": 22, ... },
  "scores": {
    "overall": 75, "risk_label": "High Risk", "risk_color": "#f97316",
    "diet_quality": 80, "lifestyle": 60, "accessibility": 50,
    "emotional_eating": 70, "hydration": 40,
    "barriers": ["High junk food consumption", "Sleep deprivation"]
  },
  "tips": ["Tip 1", "Tip 2", "Tip 3"]
}
```

---

## 🐛 Common Issues

| Problem | Fix |
|---------|-----|
| `CORS error` in browser console | Make sure `flask-cors` is installed and `CORS(app)` is in `app.py` |
| `fetch` fails with "Failed to fetch" | Backend not running — run `python app.py` first |
| Charts not rendering | Check browser console; ensure Chart.js CDN loaded |
| `No results found` on dashboard | Don't open dashboard directly — go through the form first |
| Port 5000 in use (Mac AirPlay) | Change to `app.run(port=5001)` and update `API_BASE` in `form.js` |

---

## ⏱️ Timeline

| Time | Goal |
|------|------|
| 2h | Backend `/analyze` returns correct JSON · Form submits and redirects |
| 4h | Dashboard renders charts · Barriers + tips displaying correctly |
| 8h | UI polished · All 5 sample profiles tested · Demo script ready |
