import json
from typing import Any, Dict, Optional

import requests

from app.config.settings import MODEL_NAME, OLLAMA_BASE_URL


class OllamaService:
    def __init__(self, model_name: Optional[str] = None):
        self.base_url = OLLAMA_BASE_URL.rstrip("/")
        self.model_name = model_name or MODEL_NAME

    def generate(self, prompt: str) -> str:
        try:
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
            }
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=(10, 300),
            )
            response.raise_for_status()
            data = response.json()
            if isinstance(data, dict):
                return data.get("response", "")
            return str(data)
        except Exception:
            return ""

    def generate_json(self, prompt: str) -> Dict[str, Any]:
        try:
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "format": "json",
                "stream": False,
            }
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=(10, 300),
            )
            response.raise_for_status()
            data = response.json()
            if isinstance(data, dict):
                content = data.get("response", data)
                if isinstance(content, dict):
                    return content
                if isinstance(content, str) and content.strip():
                    try:
                        return json.loads(content)
                    except ValueError:
                        return {}
            return {}
        except Exception:
            return {}