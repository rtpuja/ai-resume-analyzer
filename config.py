"""
Configuration & constants for the Resume Analyzer.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ── Azure OpenAI ────────────────────────────────────────────────
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY", "")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "")
AZURE_DEPLOYMENT_NAME = os.getenv("AZURE_DEPLOYMENT_NAME", "")
AZURE_API_VERSION = os.getenv("AZURE_API_VERSION", "2024-02-01")

if not all([AZURE_OPENAI_API_KEY, AZURE_OPENAI_ENDPOINT, AZURE_DEPLOYMENT_NAME]):
    raise EnvironmentError(
        "Azure OpenAI not configured. Copy .env.example -> .env and add your "
        "AZURE_OPENAI_API_KEY, AZURE_OPENAI_ENDPOINT, and AZURE_DEPLOYMENT_NAME."
    )

# ── LLM ─────────────────────────────────────────────────────────
LLM_TEMPERATURE = 0.1   # very low for consistent structured output

# ── UI ──────────────────────────────────────────────────────────
APP_TITLE = "AI Resume Analyzer"
APP_ICON = "📄"
