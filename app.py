import streamlit as st
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os
import requests
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
from datetime import datetime

# ------------------ CONFIG ------------------
load_dotenv()

st.set_page_config(
    page_title="TRIPGENIX",
    page_icon="🧭",
    layout="wide"
)

# ------------------ SESSION STATE ------------------
if "trip_history" not in st.session_state:
    st.session_state.trip_history = []

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

# ------------------ HF CLIENT ------------------
client = InferenceClient(
    model="HuggingFaceH4/zephyr-7b-beta",
    token=os.getenv("HF_TOKEN")
)

# ------------------ WEATHER FUNCTION ------------------
def get_weather(city):
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        return "❌ WEATHER_API_KEY missing in .env"

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}

    try:
        res = requests.get(url, params=params).json()
        if res.get("cod") != 200:
            return "⚠️ Weather not available"
        desc = res["weather"][0]["description"].title()
        temp = res["main"]["temp"]
        return f"🌤️ {desc}, 🌡️ {temp}°C"
    except:
        return "⚠️ Weather API failed"

# ------------------ DISTANCE FUNCTION ------------------
def get_distance(source, destination):
    try:
        geolocator = Nominatim(user_agent="tripgenix_app")
        loc1 = geolocator.geocode(source, timeout=10)
        loc2 = geolocator.geocode(destination, timeout=10)
        if not loc1 or not loc2:
            return None
        return int(geodesic((loc1.latitude, loc1.longitude), (loc2.latitude, loc2.longitude)).km)
    except:
        return None

# ------------------ SMART TRANSPORT OPTIONS ------------------
def transport_options(distance, travel_date):
    """
    Calculates estimated prices based on distance and seasonal demand.
    """
    month = travel_date.month
    # Peak seasons in India: Summer (May-June) and Winter/Holidays (Nov-Dec)
    is_peak = month in [5, 6, 11, 12]
    multiplier = 1.35 if is_peak else 1.0
    season_name = "Peak Season" if is_peak else "Off-Peak Season"

    if distance < 350:
        bus_min, bus_max = int(450 * multiplier), int(1100 * multiplier)
        train_min, train_max = int(500 * multiplier), int(1300 * multiplier)
        return f"**Mode: Short Distance ({season_name})**\n- 🚌 Bus: ₹{bus_min} – ₹{bus_max}\n- 🚆 Train: ₹{train_min} – ₹{train_max}"
    
    elif distance < 900:
        train_min, train_max = int(1200 * multiplier), int(2600 * multiplier)
        flight_min, flight_max = int(3200 * multiplier), int(5800 * multiplier)
        return f"**Mode: Medium Distance ({season_name})**\n- 🚆 Train: ₹{train_min} – ₹{train_max}\n- ✈️ Flight: ₹{flight_min} – ₹{flight_max}"
    
    else:
        train_min, train_max = int(2200 * multiplier), int(4800 * multiplier)
        flight_min, flight_max = int(4800 * multiplier), int(9500 * multiplier)
        return f"**Mode: Long Distance ({season_name})**\n- 🚆 Train: ₹{train_min} – ₹{train_max}\n- ✈️ Flight: ₹{flight_min} – ₹{flight_max}"

# ------------------ DOMAIN FILTER ------------------
def is_allowed_query(user_input):
    text = user_input.lower().strip()
    blocked = ["coding", "programming", "politics", "bitcoin", "exam", "scholarship"]
    if any(word in text for word in blocked): return False
    return True

# ------------------ TRIP PLANNER ------------------
def plan_trip(source, destination, days, budget, distance, transport_info, weather_info):
    system_msg = "You are TripGenix, a strict Travel Assistant. Provide detailed itineraries, safety tips, and food recommendations."
    user_msg = f"""
    Source: {source} | Destination: {destination} | Days: {days} | Budget: {budget}
    Distance: {distance} km
    Weather: {weather_info}
    Transport: {transport_info}
    Please generate a professional day-wise itinerary.
    """
    try:
        response = client.chat_completion(
            messages=[{"role": "system", "content": system_msg}, {"role": "user", "content": user_msg}],
            max_tokens=1200, temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"AI Generation failed: {str(e)}"

# ------------------ SIDEBAR ------------------
st.sidebar.title("🧳 Trip Details")
source = st.sidebar.text_input("📍 Source", placeholder="e.g. Delhi")
destination = st.sidebar.text_input("🏖️ Destination", placeholder="e.g. Manali")
from_date = st.sidebar.date_input("📅 From Date")
to_date = st.sidebar.date_input("📅 To Date")
budget = st.sidebar.number_input("💰 Budget (INR)", min_value=1000, step=1000)

# Validation Logic
date_error = to_date < from_date
if date_error:
    st.sidebar.error("❌ 'To Date' cannot be before 'From Date'")

generate = st.sidebar.button("🚀 Generate Trip Plan")

if st.sidebar.button("🧹 Clear All"):
    st.session_state.trip_history = []
    st.session_state.chat_messages = []
    st.rerun()

# ------------------ MAIN UI ------------------
st.markdown("<h1 style='text-align:center;'>🧭 TRIPGENIX</h1>", unsafe_allow_html=True)

if generate:
    if date_error:
        st.error("Cannot generate plan: Please fix the dates in the sidebar.")
    elif not source or not destination:
        st.warning("Please provide both Source and Destination.")
    else:
        with st.spinner("Analyzing routes, weather, and seasonal prices..."):
            days = (to_date - from_date).days + 1
            distance = get_distance(source, destination)
            
            if distance:
                weather = get_weather(destination)
                transport = transport_options(distance, from_date)
                itinerary = plan_trip(source, destination, days, budget, distance, transport, weather)
                
                st.session_state.trip_history.append({
                    "source": source, "destination": destination, "itinerary": itinerary
                })
            else:
                st.error("Could not find locations. Please check the spelling.")

# ------------------ DISPLAY ------------------
if st.session_state.trip_history:
    for trip in reversed(st.session_state.trip_history):
        with st.expander(f"✨ Trip: {trip['source']} to {trip['destination']}", expanded=True):
            st.markdown(trip["itinerary"])

# ------------------ CHAT ------------------
st.divider()
st.subheader("💬 Ask TripGenix Anything")
for msg in st.session_state.chat_messages:
    with st.chat_message(msg["role"]): st.markdown(msg["content"])

u_input = st.chat_input("Ask about local food, hotels, or safety...")
if u_input:
    st.session_state.chat_messages.append({"role": "user", "content": u_input})
    with st.chat_message("assistant"):
        if is_allowed_query(u_input):
            res = client.chat_completion(
                messages=[{"role": "system", "content": "You are TripGenix travel assistant."}] + st.session_state.chat_messages,
                max_tokens=500
            )
            reply = res.choices[0].message.content
        else:
            reply = "I only assist with travel and location-based queries."
        st.markdown(reply)
        st.session_state.chat_messages.append({"role": "assistant", "content": reply})