"""
Child Agent 0: Geocoding Agent
Converts location names to latitude and longitude using Nominatim API
"""

import requests
from typing import Dict, Optional, Tuple
from dataclasses import dataclass


@dataclass
class GeocodingResult:
    """Result from geocoding operation"""
    latitude: float
    longitude: float
    display_name: str
    found: bool


class GeocodingAgent:
    """Geocoding Agent - Converts place names to coordinates"""
    
    NOMINATIM_BASE_URL = "https://nominatim.openstreetmap.org/search"
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'TourismParentAgent/1.0'
        }
    
    def geocode(self, place_name: str) -> GeocodingResult:
        """
        Convert a place name to coordinates using Nominatim API
        
        Args:
            place_name: Name of the place to geocode
            
        Returns:
            GeocodingResult with coordinates or PLACE_NOT_FOUND signal
        """
        if not place_name or not place_name.strip():
            return GeocodingResult(
                latitude=0.0,
                longitude=0.0,
                display_name="",
                found=False
            )
        
        params = {
            'q': place_name.strip(),
            'format': 'json',
            'limit': 1
        }
        
        try:
            response = requests.get(
                self.NOMINATIM_BASE_URL,
                params=params,
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            
            if not data or len(data) == 0:
                return GeocodingResult(
                    latitude=0.0,
                    longitude=0.0,
                    display_name="",
                    found=False
                )
            
            location = data[0]
            return GeocodingResult(
                latitude=float(location['lat']),
                longitude=float(location['lon']),
                display_name=location.get('display_name', place_name),
                found=True
            )
            
        except Exception as e:
            print(f"Geocoding error: {e}")
            return GeocodingResult(
                latitude=0.0,
                longitude=0.0,
                display_name="",
                found=False
            )
    
    def get_coordinates(self, place_name: str) -> Tuple[Optional[float], Optional[float]]:
        """
        Simplified method to get coordinates
        
        Returns:
            Tuple of (latitude, longitude) or (None, None) if not found
        """
        result = self.geocode(place_name)
        if result.found:
            return (result.latitude, result.longitude)
        return (None, None)

