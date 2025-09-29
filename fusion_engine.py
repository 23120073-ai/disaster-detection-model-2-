# src/fusion_engine.py

def assess_risk(weather, tweets, news, tsunami_alerts=None, high_tide=False):
    reasons = []
    score = 0
    desc = weather["desc"].lower()

    # 🌦 Weather-based rules
    if weather["wind"] > 60:
        score += 3
        reasons.append("Severe wind detected")
    elif weather["wind"] > 30:
        score += 2
        reasons.append("Strong wind detected")

    if "rain" in desc:
        score += 2
        reasons.append("Heavy rain detected")

    if "storm" in desc or "cyclone" in desc:
        score += 3
        reasons.append("Storm/Cyclone conditions")

    # 🌊 Tsunami
    if tsunami_alerts and any(city.lower() in [t.lower() for t in tsunami_alerts] for city in [weather.get("city", "")]):
        score += 5
        reasons.append("Tsunami threat detected")

    # 🌊 High Tide
    if high_tide:
        score += 2
        reasons.append("High tide warning")

    # 📰 Social + news signals
    if tweets:
        score += 2
        reasons.append(f"{len(tweets)} Twitter alerts")
    if news:
        score += 2
        reasons.append(f"{len(news)} News alerts")

    # Final risk
    if score >= 7:
        risk = "high"
    elif score >= 3:
        risk = "medium"
    else:
        risk = "low"

    reason_text = ", ".join(reasons) if reasons else "No major threats detected"
    return risk, reason_text
