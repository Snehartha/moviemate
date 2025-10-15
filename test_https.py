import requests

try:
    r = requests.get("https://www.google.com", timeout=5)
    print("Google test passed:", r.status_code)
except Exception as e:
    print("HTTPS test failed:", e)
