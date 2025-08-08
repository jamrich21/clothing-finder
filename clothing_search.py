import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BING_SEARCH_API_KEY")
ENDPOINT = "https://api.bing.microsoft.com/v7.0/images/visualsearch"

def search_clothing(image_path):
    headers = {
        "Ocp-Apim-Subscription-Key": API_KEY,
    }
    files = {
        'image': open(image_path, 'rb')
    }
    params = {
        "mkt": "en-US"
    }

    response = requests.post(ENDPOINT, headers=headers, files=files, params=params)
    data = response.json()

    print("🔍 Results:")
    if 'tags' in data:
        for tag in data['tags']:
            for action in tag.get('actions', []):
                if action['actionType'] == 'VisualSearch':
                    for item in action.get('data', []):
                        name = item.get('name', 'No Name')
                        url = item.get('hostPageUrl', 'No URL')
                        print(f"🧥 {name}\n🔗 {url}\n")
    else:
        print("No clothing detected.")

# Example usage:
# Replace "example.jpg" with your own image file
search_clothing("example.jpg")
