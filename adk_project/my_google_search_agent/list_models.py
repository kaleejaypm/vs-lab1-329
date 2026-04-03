import os
import requests

API_KEY = os.environ.get("GOOGLE_API_KEY") or "YAIzaSyDtQdskOQgK678Vxal0apgb2tiPdvaEBjg"
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"

response = requests.get(url)
if response.ok:
    models = response.json().get("models", [])
    print("Available models:")
    for model in models:
        print(model.get("name"))
else:
    print("Error:", response.status_code, response.text)
