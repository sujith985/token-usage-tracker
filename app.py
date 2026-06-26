import json
import os

from dotenv import load_dotenv
from google import genai

from token_tracker import TokenTracker

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

tracker = TokenTracker()

# First LLM call
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain Artificial Intelligence in 50 words."
)

usage = response.usage_metadata

tracker.add_usage(
    usage.prompt_token_count,
    usage.candidates_token_count
)

# Save session summary
result = tracker.save()

print(json.dumps(result, indent=4))