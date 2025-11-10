from dotenv import load_dotenv
load_dotenv()
from app.claude_client import call_claude
try:
    print("Calling Claude (short test)...")
    print(call_claude("test", "system prompt", max_tokens=20))
except Exception as e:
    import traceback; traceback.print_exc()
