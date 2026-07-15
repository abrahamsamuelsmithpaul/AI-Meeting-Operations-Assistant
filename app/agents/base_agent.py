from pathlib import Path

from app.services.ollama_service import OllamaService


class BaseAgent:

    def __init__(self, prompt_file: str):

        self.ollama = OllamaService()

        prompt_path = (
            Path(__file__).resolve().parents[1]
            / "prompts"
            / prompt_file
        )

        self.prompt_template = prompt_path.read_text(
            encoding="utf-8"
        )

    def build_prompt(self, **kwargs):

        prompt = self.prompt_template

        for key, value in kwargs.items():

            prompt = prompt.replace(
                "{" + key + "}",
                str(value)
            )

        return prompt

    def ask_llm(self, prompt: str):

        return self.ollama.generate(prompt)

    def ask_json(self, prompt: str):

        return self.ollama.generate_json(prompt)