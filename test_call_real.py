# test_call_real.py
from dotenv import load_dotenv
load_dotenv()
from app.claude_client import call_claude
import traceback

try:
    print("Calling Claude (real) — this will use ANTHROPIC_API_KEY from .env or env vars")
    out = call_claude("Short test prompt", "System: be concise", max_tokens=120)
    print("Response:\n", out)
except Exception as e:
    print("Exception during call_claude():")
    traceback.print_exc()
