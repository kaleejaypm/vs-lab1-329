import os
import sys
# Add the parent directory to sys.path to allow importing from adk_utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


from dotenv import load_dotenv
from pathlib import Path

from google.adk import Agent
from google.genai import types
from google.adk.tools import google_search  # The Google Search tool
from google.adk.models import Gemini, LlmResponse
from google.adk.apps.app import App

from adk_utils.plugins import Graceful429Plugin



# Explicitly load the .env file from this directory
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)
# Debug: Print the GOOGLE_API_KEY value to verify it is loaded
print("[DEBUG] GOOGLE_API_KEY:", os.environ.get("GOOGLE_API_KEY"))

# Retry options help avoid the occasional error from popular models
# receiving too many requests at once.
RETRY_OPTIONS = types.HttpRetryOptions(initial_delay=1, max_delay=3, attempts=30)

root_agent = Agent(
    name="google_search_agent",
    description="Answer questions using Google Search.",
    # Explicitly pass the API key from the environment
    model=Gemini(
        model=os.getenv("MODEL"),
        api_key=os.getenv("API_KEY"),
        retry_options=RETRY_OPTIONS
    ),
    instruction="You are an expert researcher. You stick to the facts.",
    # tools: functions to enhance the model's capabilities.
    # Add the google_search tool below.
)

graceful_plugin = Graceful429Plugin(
    name="graceful_429_plugin",
    fallback_text={
        "movie": "**[Simulated Response via 429 Graceful Fallback]**\n\nI am currently experiencing high demand due to quota exhaustion, but some recent popular movies in India include Bihu Attack and Border 2.",
        "news": "**[Simulated Response via 429 Graceful Fallback]**\n\nI am currently experiencing high demand due to quota exhaustion, but recent global news includes technological advancements, economic shifts, and ongoing international developments.",
        "default": "**[Simulated Response via 429 Graceful Fallback]**\n\nI am currently experiencing high demand due to quota exhaustion. Please try your request again later."
    }
)

# UNCOMMENT THE LINE BELOW TO TEST FAILOVER:
# graceful_plugin.apply_test_failover(root_agent)

graceful_plugin.apply_429_interceptor(root_agent)

app = App(
    name="my_google_search_agent",
    root_agent=root_agent,
    plugins=[graceful_plugin]
)
