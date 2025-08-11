# basic setup
import requests
import json
from pprint import pprint

# Base URL for our practice API
BASE_URL = "https://jsonplaceholder.typicode.com"



#Helper function to display API responses nicely

def pretty_print_response(response):
    print(f"\n{'='*50}")
    print(f"📍 URL: {response.url}")
    print(f"📊 Status Code: {response.status_code}")
    print(f"📝 Response Data:")
    print(json.dumps(response.json(), indent=2)[:500] + "...")
    print('='*50)