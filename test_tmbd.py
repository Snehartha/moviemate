import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
url = f"https://api.themoviedb.org/3/movie/popular?api_key=bc97f8d9ede60e8e5d8b95146a901f76"


response = requests.get(url)

if response.status_code == 200:
    print("API is working!")
    data = response.json()
    print("First movie:", data['results'][0]['title'])
else:
    print("API not working. Status code:", response.status_code)
    print(response.text)
