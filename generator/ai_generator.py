import os
import sys
from typing import Optional

# Load environment variables
from dotenv import load_dotenv

load_dotenv()

# Try to import OpenAI; if missing, we'll fall back later
try:
    import openai
except ImportError:
    openai = None  # type: ignore

# Try to import Hugging Face components for fallback
try:
    from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
except ImportError:
    pipeline = None  # type: ignore

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

