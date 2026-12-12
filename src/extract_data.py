import requests
import json
from pathlib import Path

def extract_data(url:str) -> list:
    response = requests.get(url)
    data = response.json()

    output_path = 'data/weather_data.json'
    output_dir = Path(output_path).parent