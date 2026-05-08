# backend/app.py
# Pure API server — returns JSON only, never HTML.
# Frontend fetches this data and renders it.
#
# RUN: python app.py
# API BASE URL: http://localhost:5000

from flask import Flask, request, jsonify
from flask_cors import CORS          # Allows frontend (different port) to call this API
from scorer import calculate_risk_score
from ai_advisor import get_ai_tips
import json

app = Flask(__name__)
CORS(app)   # IMPORTANT: without this, browser will block frontend → backend calls


# ─────────────────────────────────────────
#  POST /analyze
#  Body: JSON with user profile fields
#  Returns: risk scores + barriers + AI tips
# ─────────────────────────────────────────
@app.route('/analyze', methods=['POST'])
def analyze():
    # Read JSON body sent by the frontend
    body = request.get_json()

    if not body:
        return jsonify({"error": "No data received"}), 400

    # Build user dict with safe defaults for missing fields
    user = {
        "name":                 body.get("name", "User"),
        "age":                  int(body.get("age", 25)),
        "meals_per_day":        int(body.get("meals_per_day", 3)),
        "veggies_per_day":      int(body.get("veggies_per_day", 1)),
        "junk_food_per_week":   int(body.get("junk_food_per_week", 3)),
        "water_glasses":        int(body.get("water_glasses", 4)),
        "sleep_hours":          float(body.get("sleep_hours", 6)),
        "stress_level":         int(body.get("stress_level", 5)),
        "budget":               body.get("budget", "medium"),
        "cooking_time":         body.get("cooking_time", "sometimes"),
        "skips_breakfast":      body.get("skips_breakfast", "no"),
        "emotional_eating":     body.get("emotional_eating", "sometimes"),
        "cultural_food_access": body.get("cultural_food_access", "yes"),
        "exercise_days":        int(body.get("exercise_days", 2)),
    }

    # Run scoring logic
    scores = calculate_risk_score(user)

    # Get AI tips (Claude API or fallback)
    tips = get_ai_tips(user, scores)

    # Return everything as JSON — frontend will render it
    return jsonify({
        "user":   user,
        "scores": scores,
        "tips":   tips
    })


# ─────────────────────────────────────────
#  GET /samples
#  Returns all sample test profiles
# ─────────────────────────────────────────
@app.route('/samples', methods=['GET'])
def samples():
    with open('data/sample_data.json') as f:
        return jsonify(json.load(f))


# ─────────────────────────────────────────
#  GET /barriers
#  Returns barrier reference dictionary
# ─────────────────────────────────────────
@app.route('/barriers', methods=['GET'])
def barriers():
    with open('data/barriers.json') as f:
        return jsonify(json.load(f))


# ─────────────────────────────────────────
#  GET /health
#  Simple ping to check if server is alive
# ─────────────────────────────────────────
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "message": "NutriScan API is running"})


if __name__ == '__main__':
    print("🥗 NutriScan Backend API running at http://localhost:5000")
    print("   Endpoints: POST /analyze  |  GET /samples  |  GET /health")
    app.run(debug=True, port=5000)
