import os
import requests

def list_models():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY is not set in the environment.")
        return

    url = "https://generativelanguage.googleapis.com/v1beta/models"
    headers = {"Authorization": f"Bearer {api_key}"}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        models = response.json()
        print("Available models:")
        for model in models.get("models", []):
            print(f"- {model['name']}: {model.get('description', 'No description')}\n")
    else:
        print(f"Error: {response.status_code} - {response.text}")

if __name__ == "__main__":
    list_models()