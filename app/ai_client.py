import os
import httpx
from typing import List, Dict, Any

OPENAI_ENDPOINT = os.getenv("OPENAI_ENDPOINT")  # e.g. https://api.openai.com/v1/chat/completions
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")    # secret (local .env, or Azure secretref)
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")