"""GeoMonitor CLI — Phase I entry point."""

from usgs_client import fetch_earthquakes
from earthquake import parse_earthquake, filter_by_magnitude, filter_by_keyword
from display import format_earthquake, display_earthquakes
import requests


def run():
    """Fetch earthquake data from the USGS and display results."""
    print("GeoMonitor — Earthquake Tracker")
    print("=" * 40)

    # Fetch raw earthquake data from the USGS API
    # TODO: Handle errors gracefully if the USGS API is unavailable
    #       (currently the app will crash on network failures)
    
    raw_features = []
    try:
        raw_features = fetch_earthquakes(time_period="day")
        print(f"\nFetched {len(raw_features)} earthquake records from USGS.\n")
    except (requests.Timeout, requests.HTTPError, requests.ConnectionError):
        print("Error: Unable to fetch earthquake data from USGS.")

    # TODO: Parse each raw feature into a simplified earthquake dict
    #       using parse_earthquake() from earthquake.py
    quakes = [parse_earthquake(feature) for feature in raw_features]

    # TODO: Apply filters (by magnitude, by keyword)
    #       using filter functions from earthquake.py
    quakes = filter_by_magnitude(quakes, min_mag=3.0)
    quakes = filter_by_keyword(quakes, keyword="California")

    # TODO: Display the results using functions from display.py
    for eq in quakes:
        formatted_eq = format_earthquake(eq)
        display_earthquakes([formatted_eq])

  
    
   

    # For now, show a sample of the raw data so you can see what you're working with
    """
    if raw_features:
        sample = raw_features[1]
        print("Sample raw feature (you'll transform these into something readable):")
        print(f"  ID:        {sample.get('id', 'N/A')}")
        print(f"  Magnitude: {sample['properties'].get('mag', 'N/A')}")
        print(f"  Place:     {sample['properties'].get('place', 'N/A')}")
        print(f"  Time (ms): {sample['properties'].get('time', 'N/A')}")
        print()
        print("Run 'pytest' to see which tests are waiting for you!")

    """
if __name__ == "__main__":
    run()
