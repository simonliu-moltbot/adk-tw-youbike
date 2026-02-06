import requests
import json
from typing import List, Dict, Any, Optional

# Taipei YouBike 2.0 Open Data URL
YOUBIKE_API_URL = "https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json"

def _fetch_data() -> List[Dict[str, Any]]:
    """
    Fetch the latest YouBike 2.0 data from the Taipei City Open Data API.
    Returns a list of station dictionaries.
    """
    try:
        response = requests.get(YOUBIKE_API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching YouBike data: {e}")
        return []

def search_stations(keyword: str) -> str:
    """
    Search for YouBike 2.0 stations by name or address.
    
    Args:
        keyword: The search term (e.g., 'Taipei 101', 'Xinyi').
        
    Returns:
        A JSON string containing matching stations with their status (bikes available, empty spaces).
    """
    data = _fetch_data()
    if not data:
        return "Error: Unable to fetch YouBike data."
    
    keyword_lower = keyword.lower()
    matches = []
    
    for station in data:
        # Check name (sna) and address (ar)
        # API fields: sna (Name like 'YouBike2.0_StationName'), ar (Address), sbi (Bikes), bemp (Spaces)
        name = station.get('sna', '').replace('YouBike2.0_', '')
        address = station.get('ar', '')
        
        if keyword_lower in name.lower() or keyword_lower in address.lower():
            matches.append({
                "station": name,
                "bikes_available": station.get('sbi'),
                "empty_spaces": station.get('bemp'),
                "update_time": station.get('mday'),
                "address": address
            })
            
    if not matches:
        return f"No stations found matching '{keyword}'."
        
    # Limit results to top 10 to avoid token overflow
    return json.dumps(matches[:10], ensure_ascii=False, indent=2)

def get_station_status(exact_name: str) -> str:
    """
    Get detailed status for a specific station.
    
    Args:
        exact_name: The approximate or exact name of the station.
    
    Returns:
        Status string.
    """
    # Reuse search logic but return the first best match
    result = search_stations(exact_name)
    return result
