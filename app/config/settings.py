"""
Application Configuration
"""

import os

MODEL_NAME = "llama3.2:latest"

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    os.getenv("OLLAMA_HOST", "http://34.207.216.209:11434"),
).strip()

TEMPERATURE = 0.2

TOP_P = 0.9

MAX_TOKENS = 2048

DATABASE_NAME = "meeting_ops.db"

LOG_LEVEL = "INFO"

OUTPUT_DIRECTORY = "data/outputs"

TRANSCRIPT_DIRECTORY = "data/transcripts"