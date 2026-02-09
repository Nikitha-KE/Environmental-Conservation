def recommend(temp, anomaly, hour, weekend):
    if anomaly == -1:
        return "⚠️ Abnormal spike detected. Check appliances."

    if temp < 25:
        return "🌿 Outside cool. Turn off AC."

    if hour > 22:
        return "🌙 Reduce night energy usage."

    if weekend == 1:
        return "📅 Weekend mode: conserve power."

    return "✅ Energy usage optimal."
