"""
Parent Agent: Tourism Parent Agent
Orchestrates all child agents and coordinates the tourism system
"""

import re
from typing import Optional
from geocoding_agent import GeocodingAgent, GeocodingResult
from weather_agent import WeatherAgent
from places_agent import PlacesAgent


class TourismParentAgent:
    """Parent Agent - Orchestrates the multi-agent tourism system"""
    
    def __init__(self):
        self.geocoding_agent = GeocodingAgent()
        self.weather_agent = WeatherAgent()
        self.places_agent = PlacesAgent()
    
    def _extract_location(self, user_input: str) -> Optional[str]:
        """
        Extract location name from user input
        Looks for patterns like "going to X", "visit X", "in X", etc.
        """
        user_input_lower = user_input.lower()
        
        # Common patterns for location extraction
        patterns = [
            r"going to ([^,\.\?\!]+)",
            r"visit ([^,\.\?\!]+)",
            r"in ([A-Z][a-zA-Z\s]+)",
            r"to ([A-Z][a-zA-Z\s]+)",
            r"plan my trip to ([^,\.\?\!]+)",
            r"trip to ([^,\.\?\!]+)",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                location = match.group(1).strip()
                # Clean up common trailing words
                location = re.sub(r'\s+(and|what|where|the|let\'s|let\s+us).*$', '', location, flags=re.IGNORECASE)
                return location.strip()
        
        # If no pattern matches, try to find capitalized words (likely place names)
        words = user_input.split()
        capitalized = [w for w in words if w[0].isupper() and len(w) > 2]
        if capitalized:
            return ' '.join(capitalized[:3])  # Take first few capitalized words
        
        return None
    
    def _needs_weather(self, user_input: str) -> bool:
        """Check if user input asks for weather information"""
        weather_keywords = [
            'temperature', 'temp', 'weather', 'rain', 'precipitation',
            'forecast', 'climate', 'celsius', 'fahrenheit', 'hot', 'cold',
            'sunny', 'cloudy', 'rainy', 'snow'
        ]
        user_input_lower = user_input.lower()
        return any(keyword in user_input_lower for keyword in weather_keywords)
    
    def _needs_places(self, user_input: str) -> bool:
        """Check if user input asks for places/attractions to visit"""
        places_keywords = [
            'places', 'attractions', 'visit', 'see', 'sightseeing',
            'tourist', 'landmarks', 'plan', 'trip', 'go', 'explore',
            'what to do', 'where to go'
        ]
        user_input_lower = user_input.lower()
        return any(keyword in user_input_lower for keyword in places_keywords)
    
    def process_request(self, user_input: str) -> str:
        """
        Main method to process user travel request
        
        Args:
            user_input: User's travel query
            
        Returns:
            Clean, minimal, human-friendly response
        """
        data = self.process_request_structured(user_input)
        return data['response']
    
    def process_request_structured(self, user_input: str) -> dict:
        """
        Process request and return structured data
        
        Args:
            user_input: User's travel query
            
        Returns:
            Dictionary with response, weather, places, and location
        """
        # Extract location
        location = self._extract_location(user_input)
        
        if not location:
            return {
                'response': "I'd be happy to help plan your trip! Could you please tell me which place you'd like to visit?",
                'weather': None,
                'places': [],
                'location': None
            }
        
        # Geocode the location
        geocode_result = self.geocoding_agent.geocode(location)
        
        if not geocode_result.found:
            return {
                'response': "I'm sorry, I don't recognize that place.",
                'weather': None,
                'places': [],
                'location': None
            }
        
        # Determine what information is needed
        needs_weather = self._needs_weather(user_input)
        needs_places = self._needs_places(user_input)
        
        # If neither is explicitly requested, default to places (trip planning)
        if not needs_weather and not needs_places:
            needs_places = True
        
        # Use geocoded display name for better accuracy
        display_location = geocode_result.display_name.split(',')[0] if geocode_result.display_name else location
        
        # Collect responses
        responses = []
        weather_info = None
        attractions = []
        
        # Get weather if needed
        if needs_weather:
            weather_info = self.weather_agent.get_weather(
                geocode_result.latitude,
                geocode_result.longitude
            )
            if weather_info:
                responses.append(f"In {display_location} it's {weather_info.lower()}")
        
        # Get places if needed
        if needs_places:
            attractions = self.places_agent.get_attractions(
                geocode_result.latitude,
                geocode_result.longitude
            )
            if attractions:
                if responses:
                    responses.append("And these are the places you can go:")
                else:
                    responses.append(f"In {display_location} these are the places you can go:")
                
                # Format attractions list for text response (legacy)
                places_list = '\n'.join(f"• {attraction}" for attraction in attractions)
                responses.append(places_list)
            elif not needs_weather:
                # Only if no weather was requested and no places found
                responses.append(f"I couldn't find specific attractions for {display_location}.")
        
        # Combine responses
        response_text = '\n'.join(responses) if responses else f"I couldn't retrieve information for {display_location}. Please try again."
        
        return {
            'response': response_text,
            'weather': weather_info,
            'places': attractions,
            'location': display_location
        }

