"""
Child Agent 2: Places Agent
Suggests tourist attractions using Overpass API
"""

import requests
from typing import List, Optional


class PlacesAgent:
    """Places Agent - Finds tourist attractions near a location"""
    
    OVERPASS_API_URL = "https://overpass-api.de/api/interpreter"
    
    def get_attractions(self, latitude: float, longitude: float, limit: int = 5) -> List[str]:
        """
        Fetch tourist attractions near given coordinates
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            limit: Maximum number of attractions to return (default: 5)
            
        Returns:
            List of attraction names
        """
        # Overpass QL query to find tourist attractions
        # Searching for tourism-related POIs within ~5km radius
        query = f"""
[out:json][timeout:25];
(
  node["tourism"](around:5000,{latitude},{longitude});
  way["tourism"](around:5000,{latitude},{longitude});
  relation["tourism"](around:5000,{latitude},{longitude});
  node["historic"](around:5000,{latitude},{longitude});
  way["historic"](around:5000,{latitude},{longitude});
  node["leisure"="park"](around:5000,{latitude},{longitude});
  way["leisure"="park"](around:5000,{latitude},{longitude});
  node["amenity"="museum"](around:5000,{latitude},{longitude});
  way["amenity"="museum"](around:5000,{latitude},{longitude});
);
out body;
>;
out skel qt;
"""
        
        try:
            response = requests.post(
                self.OVERPASS_API_URL,
                data={'data': query},
                timeout=30
            )
            response.raise_for_status()
            
            data = response.json()
            elements = data.get('elements', [])
            
            attractions = []
            seen_names = set()
            
            # Extract names from elements
            for element in elements:
                if 'tags' in element:
                    tags = element['tags']
                    # Priority order for getting the name
                    name = (
                        tags.get('name') or
                        tags.get('name:en') or
                        tags.get('official_name') or
                        tags.get('alt_name')
                    )
                    
                    if name and name not in seen_names:
                        # Check if it's a relevant tourism/historic/leisure feature
                        if any(key in tags for key in ['tourism', 'historic', 'leisure', 'amenity']):
                            attractions.append(name.strip())
                            seen_names.add(name.strip())
                            
                            if len(attractions) >= limit:
                                break
            
            return attractions[:limit] if attractions else []
            
        except Exception as e:
            print(f"Places fetch error: {e}")
            return []

