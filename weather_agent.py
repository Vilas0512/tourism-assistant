"""
Child Agent 1: Weather Agent
Fetches current and forecasted weather using Open-Meteo API
"""

import requests
from typing import Optional, Dict
from datetime import datetime


class WeatherAgent:
    """Weather Agent - Fetches weather data for a location"""
    
    OPEN_METEO_BASE_URL = "https://api.open-meteo.com/v1/forecast"
    
    def get_weather(self, latitude: float, longitude: float) -> Optional[str]:
        """
        Fetch current weather for given coordinates
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            
        Returns:
            Formatted weather string or None on error
        """
        params = {
            'latitude': latitude,
            'longitude': longitude,
            'current': 'temperature_2m,precipitation_probability',
            'timezone': 'auto'
        }
        
        try:
            response = requests.get(
                self.OPEN_METEO_BASE_URL,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            current = data.get('current', {})
            
            temperature = current.get('temperature_2m', 'N/A')
            precip_prob = current.get('precipitation_probability', 0)
            
            # Format the response
            if temperature != 'N/A':
                temp_str = f"{int(temperature)}°C" if isinstance(temperature, (int, float)) else str(temperature)
            else:
                temp_str = "temperature unavailable"
            
            precip_str = f"{int(precip_prob)}%" if isinstance(precip_prob, (int, float)) else "0%"
            
            return f"Currently {temp_str} with a {precip_str} chance of rain."
            
        except Exception as e:
            print(f"Weather fetch error: {e}")
            return None

