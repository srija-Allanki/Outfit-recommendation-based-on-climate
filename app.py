import requests
import streamlit as st

# Step 1: Get Weather Data
def get_weather(city):
    api_key = "c0342321977a88614ebbfd63b8904519"  # Replace with your OpenWeatherMap API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if response.status_code != 200:
        return None, None
    
    temp = data['main']['temp']
    condition = data['weather'][0]['main']
    return temp, condition

# Step 2: Outfit Suggestion Logic
def suggest_outfit(temp, condition):
    if condition and condition.lower() in ['rain', 'drizzle']:
        return "🌧️ Wear a raincoat and carry an umbrella."
    elif temp is not None and temp < 15:
        return "🧥 It's cold. Wear warm clothes like a jacket or sweater."
    elif temp is not None and temp > 30:
        return "☀️ It's hot. Wear light clothes like a t-shirt and shorts."
    else:
        return "👕 Wear comfortable, casual clothes."

# Step 3: Streamlit App UI
st.title("👗 Weather-Based Outfit Suggestion App")
city = st.text_input("Enter your city name:")

if city == "warangal":
    temp, condition = get_weather(city)
    
    if temp is None:
        st.error("❌ Couldn't fetch weather. Please check the city name.")
    else:
        st.write(f"🌡️ Temperature: {temp}°C")
        st.write(f"🌦️ Condition: {condition}")
        
        outfit = suggest_outfit(temp, condition)
        st.success(outfit)

if city == "Hyderabad":
    temp, condition = get_weather(city)
    
    if temp is None:
        st.error("❌ Couldn't fetch weather. Please check the city name.")
    else:
        st.write(f"🌡️ Temperature: {temp}°C")
        st.write(f"🌦️ Condition: {condition}")
        
        outfit = suggest_outfit(temp, condition)
        st.success(outfit)      
     
if city == "washington":
    temp, condition = get_weather(city)
    
    if temp is None:
        st.error("❌ Couldn't fetch weather. Please check the city name.")
    else:
        st.write(f"🌡️ Temperature: {temp}°C")
        st.write(f"🌦️ Condition: {condition}")
        
        outfit = suggest_outfit(temp, condition)
        st.success(outfit)      
       
