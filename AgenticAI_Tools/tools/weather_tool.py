import requests
import os
from typing import Dict, Any

def get_weather(city: str, units: str = "celsius") -> Dict[str, Any]:
    """
    Get real-time weather data from OpenWeatherMap API.
    
    To use this function:
    1. Sign up at https://openweathermap.org/api (free tier available)
    2. Get your API key
    3. Set environment variable: export OPENWEATHER_API_KEY="your_key_here"
    OR create a .env file with: OPENWEATHER_API_KEY=your_key_here
    """
    
    # Get API key from environment variable
    api_key = os.getenv("OPENWEATHER_API_KEY")
    
    if not api_key:
        return {
            "city": city.title(),
            "temperature": None,
            "units": "°C" if units == "celsius" else "°F",
            "condition": "Unknown",
            "humidity": None,
            "wind_speed": None,
            "success": False,
            "error": "API key not configured. Please set OPENWEATHER_API_KEY environment variable."
        }
    
    try:
        # OpenWeatherMap API endpoint
        base_url = "http://api.openweathermap.org/data/2.5/weather"
        
        # Set units for API call
        api_units = "metric" if units == "celsius" else "imperial"
        
        # Make API request
        params = {
            "q": city,
            "appid": api_key,
            "units": api_units
        }
        
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        
        # Parse response
        data = response.json()
        
        # Extract weather information
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["main"]
        description = data["weather"][0]["description"]
        
        unit_symbol = "°C" if units == "celsius" else "°F"
        speed_unit = "m/s" if units == "celsius" else "mph"
        
        result = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": round(temp, 1),
            "feels_like": round(feels_like, 1),
            "units": unit_symbol,
            "condition": condition,
            "description": description.title(),
            "humidity": humidity,
            "wind_speed": wind_speed,
            "speed_unit": speed_unit,
            "success": True,
            "error": None
        }
        
        return result
        
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            error_msg = f"City '{city}' not found. Please check the spelling."
        elif response.status_code == 401:
            error_msg = "Invalid API key. Please check your OPENWEATHER_API_KEY."
        else:
            error_msg = f"API error: {str(e)}"
            
        return {
            "city": city.title(),
            "temperature": None,
            "units": "°C" if units == "celsius" else "°F",
            "condition": "Unknown",
            "humidity": None,
            "wind_speed": None,
            "success": False,
            "error": error_msg
        }
        
    except requests.exceptions.RequestException as e:
        return {
            "city": city.title(),
            "temperature": None,
            "units": "°C" if units == "celsius" else "°F",
            "condition": "Unknown",
            "humidity": None,
            "wind_speed": None,
            "success": False,
            "error": f"Network error: {str(e)}"
        }
        
    except Exception as e:
        return {
            "city": city.title(),
            "temperature": None,
            "units": "°C" if units == "celsius" else "°F",
            "condition": "Unknown",
            "humidity": None,
            "wind_speed": None,
            "success": False,
            "error": f"Unexpected error: {str(e)}"
        }

def format_weather_response(weather_data: Dict[str, Any]) -> str:
    """Format weather data into a readable string."""
    if not weather_data.get("success"):
        error = weather_data.get("error", "Unable to retrieve weather data")
        return f"❌ Error: {error}"
    
    response = f"""🌤️ **Weather in {weather_data['city']}, {weather_data['country']}**

🌡️ Temperature: {weather_data['temperature']}{weather_data['units']}
🤔 Feels like: {weather_data['feels_like']}{weather_data['units']}
☁️ Condition: {weather_data['description']}
💧 Humidity: {weather_data['humidity']}%
💨 Wind Speed: {weather_data['wind_speed']} {weather_data['speed_unit']}"""
    
    return response