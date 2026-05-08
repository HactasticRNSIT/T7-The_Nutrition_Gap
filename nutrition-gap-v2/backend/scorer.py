# backend/scorer.py
# Nutrition Risk Scoring Engine — pure Python, no dependencies.
# Called by app.py. Returns a dict of scores 0–100 (higher = more at risk).

def calculate_risk_score(user):
    scores = {}
    barriers = []

    # ── 1. DIET QUALITY ──────────────────────────────────────
    diet = 0
    if user["veggies_per_day"] == 0:
        diet += 35;  barriers.append("Very low vegetable intake")
    elif user["veggies_per_day"] == 1:
        diet += 20
    elif user["veggies_per_day"] >= 3:
        diet -= 10

    if user["junk_food_per_week"] >= 5:
        diet += 35;  barriers.append("High junk food consumption")
    elif user["junk_food_per_week"] >= 3:
        diet += 15

    if user["meals_per_day"] < 2:
        diet += 20;  barriers.append("Too few meals per day")

    if user["skips_breakfast"] == "yes":
        diet += 10;  barriers.append("Regularly skips breakfast")

    scores["diet_quality"] = _clamp(diet)

    # ── 2. LIFESTYLE ─────────────────────────────────────────
    life = 0
    if user["sleep_hours"] < 6:
        life += 30;  barriers.append("Sleep deprivation (affects food choices)")
    elif user["sleep_hours"] < 7:
        life += 15

    if user["stress_level"] >= 8:
        life += 35;  barriers.append("Very high stress level")
    elif user["stress_level"] >= 6:
        life += 20

    if user["exercise_days"] == 0:
        life += 20;  barriers.append("No physical activity")
    elif user["exercise_days"] >= 4:
        life -= 10

    scores["lifestyle"] = _clamp(life)

    # ── 3. ACCESSIBILITY ─────────────────────────────────────
    access = 0
    if user["budget"] == "low":
        access += 40;  barriers.append("Low food budget")
    elif user["budget"] == "medium":
        access += 15

    if user["cultural_food_access"] == "no":
        access += 25;  barriers.append("Limited access to culturally preferred foods")

    if user["cooking_time"] == "never":
        access += 30;  barriers.append("No time or ability to cook")
    elif user["cooking_time"] == "sometimes":
        access += 10

    scores["accessibility"] = _clamp(access)

    # ── 4. EMOTIONAL EATING ──────────────────────────────────
    emo = 0
    if user["emotional_eating"] == "often":
        emo += 60;  barriers.append("Frequent emotional eating")
    elif user["emotional_eating"] == "sometimes":
        emo += 30

    if user["stress_level"] >= 7 and user["emotional_eating"] != "never":
        emo += 20

    scores["emotional_eating"] = _clamp(emo)

    # ── 5. HYDRATION ─────────────────────────────────────────
    hydro = 0
    if user["water_glasses"] < 4:
        hydro += 60;  barriers.append("Very low water intake")
    elif user["water_glasses"] < 6:
        hydro += 30;  barriers.append("Below recommended water intake")
    elif user["water_glasses"] >= 8:
        hydro -= 10

    scores["hydration"] = _clamp(hydro)

    # ── OVERALL (weighted average) ────────────────────────────
    scores["overall"] = int(
        scores["diet_quality"]    * 0.30 +
        scores["lifestyle"]       * 0.25 +
        scores["accessibility"]   * 0.20 +
        scores["emotional_eating"]* 0.15 +
        scores["hydration"]       * 0.10
    )

    # ── RISK LABEL ────────────────────────────────────────────
    o = scores["overall"]
    if   o < 30: scores["risk_label"] = "Low Risk";      scores["risk_color"] = "#22c55e"
    elif o < 55: scores["risk_label"] = "Moderate Risk"; scores["risk_color"] = "#f59e0b"
    elif o < 75: scores["risk_label"] = "High Risk";     scores["risk_color"] = "#f97316"
    else:        scores["risk_label"] = "Critical Risk"; scores["risk_color"] = "#ef4444"

    scores["barriers"] = list(dict.fromkeys(barriers))  # deduplicate, preserve order
    return scores


def _clamp(val):
    """Keep score between 0 and 100."""
    return min(max(val, 0), 100)
