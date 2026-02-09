import streamlit as st
import requests
import smtplib
from email.mime.text import MIMEText
import datetime
from src.ml_models import train_models

# ---------- CONFIG ----------
API_KEY = "5220de31e3fd3804e8b7edb9bf54a115"
SENDER_EMAIL = "nkrishna2@gitam.in"
APP_PASSWORD = "zelrhmqrbmqijkce"

HOLIDAYS = ["Sunday"]

# ---------- EMAIL ----------
def send_email(receiver, message):
    msg = MIMEText(message)
    msg["Subject"] = "⚡ Energy Alert"
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.sendmail(SENDER_EMAIL, receiver, msg.as_string())
    server.quit()

# ---------- WEATHER ----------
def get_weather():
    url = f"https://api.openweathermap.org/data/2.5/weather?q=Visakhapatnam&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    if "main" not in data:
        return None

    return {
        "temp": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "temp_min": data["main"]["temp_min"],
        "temp_max": data["main"]["temp_max"],
        "clouds": data["clouds"]["all"],
        "rain": data.get("rain", {}).get("1h", 0)
    }

# ---------- UI ----------
st.title("🌍 Environmental Conservation Smart Assistant")

email = st.text_input("📧 Register email for automatic alerts")

weather = get_weather()
if weather is None:
    st.error("Weather API error")
    st.stop()

today = datetime.datetime.today().strftime("%A")
holiday = today in HOLIDAYS

# ---------- WEATHER PANEL ----------
col1, col2, col3 = st.columns(3)

col1.metric("🌡 Temperature", weather["temp"])
col1.metric("🔻 Min Temp", weather["temp_min"])
col1.metric("🔺 Max Temp", weather["temp_max"])

col2.metric("💧 Humidity", weather["humidity"])
col2.metric("☁ Cloudiness", weather["clouds"])
col2.metric("🌧 Precipitation", weather["rain"])

col3.metric("📅 Today", today)
col3.metric("🎉 Holiday", "YES" if holiday else "NO")

# ---------- TRAIN ML ----------
rf, iso, forecast, anomaly = train_models()

# ---------- SMART ENERGY ENGINE ----------
recommendations = []

# AC / FAN logic
if weather["temp"] < 22:
    recommendations.append("🌿 Turn OFF AC. Outside is cool.")

elif weather["temp"] < 26:
    recommendations.append("🌀 Use fan instead of AC.")

else:
    recommendations.append("❄ AC justified due to high temperature.")

# HUMIDITY logic
if weather["humidity"] > 85:
    recommendations.append("💧 High humidity → prefer fan.")

current_hour = datetime.datetime.now().hour

current_hour = datetime.datetime.now().hour

# SLEEP HOURS
if current_hour >= 22 or current_hour <= 5:
    recommendations.append("🌙 Sleep hours → Turn OFF unnecessary lights.")

# DAYTIME
elif 6 <= current_hour <= 18:
    if weather["clouds"] > 70:
        recommendations.append("☁ Cloudy daytime → Turn ON lights.")
    else:
        recommendations.append("☀ Bright daylight → Turn OFF lights.")

# EVENING
else:
    recommendations.append("🌆 Evening hours → Use minimal lighting.")

# ML anomaly
if anomaly == -1:
    recommendations.append("⚠ Energy is being used more than normal. Possible wastage detected.")

# Holiday logic
if holiday:
    recommendations.append("📅 Holiday → monitor energy usage.")

# ---------- DISPLAY ----------
st.subheader("🧠 Smart Recommendation")

recommendation_text = "\n".join(recommendations)
st.success(recommendation_text)

# ---------- EMAIL ----------
if email:
    send_email(email, recommendation_text)
    st.info("📧 Recommendation sent to email")

