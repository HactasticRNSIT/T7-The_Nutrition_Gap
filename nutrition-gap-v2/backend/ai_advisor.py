# backend/ai_advisor.py
# Calls Claude API to generate personalized nutrition tips.
# Falls back to rule-based tips if API key is missing or call fails.

import requests
import os

def get_ai_tips(user, scores):
    prompt = f"""
You are a friendly nutrition advisor helping a person improve their eating habits.

Profile:
- Age: {user['age']}
- Meals/day: {user['meals_per_day']}, Veggies/day: {user['veggies_per_day']}
- Junk food/week: {user['junk_food_per_week']}, Water glasses: {user['water_glasses']}
- Sleep: {user['sleep_hours']}h, Stress: {user['stress_level']}/10
- Budget: {user['budget']}, Cooking time: {user['cooking_time']}
- Emotional eating: {user['emotional_eating']}
- Overall risk: {scores['overall']}/100
- Barriers: {', '.join(scores['barriers'][:3]) if scores['barriers'] else 'None'}

Give exactly 3 short, practical, personalized nutrition tips.
Each tip: 1-2 sentences. Be specific to their barriers.
Format: numbered list only (1. 2. 3.), no extra text.
"""

    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if api_key:
        try:
            r = requests.post(
                "https://api.anthropic.com/v1/messages",
                headers={
                    "x-api-key": api_key,
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json"
                },
                json={
                    "model": "claude-haiku-4-5-20251001",
                    "max_tokens": 300,
                    "messages": [{"role": "user", "content": prompt}]
                },
                timeout=10
            )
            if r.status_code == 200:
                text = r.json()["content"][0]["text"]
                tips = [t.strip() for t in text.strip().split('\n') if t.strip()]
                return tips[:3]
        except Exception as e:
            print(f"⚠️  AI API failed: {e} — using fallback tips")

    return _fallback_tips(user, scores)


def _fallback_tips(user, scores):
    tips = []

    if scores["diet_quality"] > 50:
        if user["veggies_per_day"] < 2:
            tips.append("🥦 Add one vegetable to every meal — even frozen veggies count and are affordable.")
        if user["junk_food_per_week"] >= 3:
            tips.append("🍟 Replace one junk food meal this week with a simple home-cooked dish like rice and lentils.")

    if scores["hydration"] > 40:
        tips.append(f"💧 You drink only {user['water_glasses']} glasses of water. Set a phone alarm every 2 hours to drink a glass.")

    if scores["lifestyle"] > 50:
        if user["sleep_hours"] < 7:
            tips.append("😴 Sleep deprivation triggers junk food cravings. Try sleeping 30 minutes earlier this week.")
        if user["stress_level"] >= 7:
            tips.append("🧘 High stress leads to poor food choices. Take a 5-minute walk before meals.")

    if scores["emotional_eating"] > 40:
        tips.append("📔 Before stress-eating, drink a full glass of water and wait 10 minutes.")

    if scores["accessibility"] > 50:
        if user["budget"] == "low":
            tips.append("💰 Eggs, lentils, bananas, and oats are cheap, filling, and highly nutritious staples.")
        if user["cooking_time"] == "never":
            tips.append("⏱️ Batch cook rice and dal once a week — 30 minutes gives you meals for days.")

    generic = [
        "🌟 Improve one meal per day instead of changing everything at once.",
        "📱 Photograph every meal for one week to build powerful habit awareness.",
        "🛒 Plan meals for the week before grocery shopping to avoid impulse junk food."
    ]
    while len(tips) < 3:
        tips.append(generic[len(tips) % len(generic)])

    return tips[:3]
