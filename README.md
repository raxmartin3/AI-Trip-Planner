🧭 TRIPGENIX – AI-Powered Travel Planning Assistant

TRIPGENIX is an AI-based Travel Planning Assistant that helps users plan trips by generating personalized itineraries based on source, destination, travel dates, budget, distance, weather, and transport options.
The application is built using Streamlit and Hugging Face large language models.

📌 Project Overview

TRIPGENIX simplifies travel planning by combining AI, real-time APIs, and smart logic.
In this project:

Users enter trip details using a sidebar interface

Distance is calculated using geolocation

Weather is fetched using a live API

Transport cost ranges are estimated intelligently

An AI model generates a day-wise travel itinerary

A chat interface allows travel-related questions

🧠 AI Model Used

Model: HuggingFaceH4/zephyr-7b-beta

Type: Instruction-tuned Chat Model

Platform: Hugging Face Inference API

The model is used for:

Generating structured itineraries

Answering travel-related questions

Providing safety tips and food recommendations

🧩 Key Features

📍 Distance calculation using geolocation

🌦️ Live weather information

🚆 Smart transport cost estimation

🗓️ Automatic trip duration calculation

🧠 AI-generated day-wise itinerary

💬 Travel-only chat assistant

🧳 Trip history tracking

🧹 Reset & clear functionality

📂 APIs & Libraries Used
External APIs

Hugging Face Inference API – AI responses

OpenWeatherMap API – Live weather data

Nominatim (OpenStreetMap) – Location geocoding

Python Libraries

Streamlit

huggingface_hub

requests

geopy

datetime

os

⚙️ Requirements

Ensure you have Python 3.8+ installed.

Install dependencies using:

pip install streamlit huggingface_hub requests geopy python-dotenv

▶️ How to Run

Clone or download the project

Navigate to the project directory

Set environment variables:

HF_TOKEN

WEATHER_API_KEY

Run the app:

streamlit run app.py

🧪 Input Parameters

Users provide:

Source location

Destination

Travel dates

Budget (INR)

The system automatically computes:

Total travel days

Distance in kilometers

Weather conditions

Transport options with price ranges

📊 Output Generated

TRIPGENIX provides:

Distance between locations

Available transport modes

Best transport recommendation

Weather & travel suitability

Day-wise itinerary (Morning / Afternoon / Evening)

Nearby food suggestions

Estimated daily costs

Emergency numbers

Do’s and Don’ts

💬 Chat Assistant

The built-in chat assistant:

Answers only travel-related queries

Blocks non-travel topics

Provides local food, safety, and stay suggestions

📁 Project Structure
├── app.py
├── README.md
└── requirements.txt

🚀 Future Improvements

Add hotel category recommendations (budget / luxury)

Integrate Google Maps Distance API

Export itinerary as PDF

Add multilingual support

Improve UI with cards & maps

Add user authentication

👨‍💻 Author

Ravi Kr.
Machine Learning, NLP & AI Enthusiast
