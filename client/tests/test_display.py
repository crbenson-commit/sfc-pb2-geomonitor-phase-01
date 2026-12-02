"""Tests for display formatting functions.

This file is intentionally empty — you'll write these tests yourself!

Write tests for:
  - format_earthquake(): Does it return a readable string with the right info?
  - display_earthquakes(): Does it handle empty lists? Non-empty lists?

See test_usgs_client.py for examples of how to structure your tests.
"""
import pytest
from earthquake import parse_earthquake
from display import format_earthquake, display_earthquakes
from main import run

SAMPLE_FEATURE_JAPAN = {
    "type": "Feature",
    "id": "us7000m4wl",
    "properties": {
        "mag": 7.5,
        "place": "18 km SW of Suzu, Japan",
        "time": 1704088209000,
        "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000m4wl",
        "detail": "https://earthquake.usgs.gov/fdsnws/event/1/query?eventid=us7000m4wl&format=geojson",
        "felt": 2816,
        "tsunami": 1,
        "alert": "red",
        "type": "earthquake",
        "title": "M 7.5 - 18 km SW of Suzu, Japan",
    },
    "geometry": {
        "type": "Point",
        "coordinates": [136.85, 37.29, 10.0],
    },
}

class TestDisplayFunctions:
  def test_format_earthquake_mag(self):
    quake = parse_earthquake(SAMPLE_FEATURE_JAPAN)
    formatted = format_earthquake(quake)
    assert "M 7.5" in formatted

  def test_format_earthquake_place(self):
    quake = parse_earthquake(SAMPLE_FEATURE_JAPAN)
    formatted = format_earthquake(quake)
    assert ", Japan" in formatted

  def test_format_earthquake_time(self):
    quake = parse_earthquake(SAMPLE_FEATURE_JAPAN)
    formatted = format_earthquake(quake)
    assert "2024" in formatted