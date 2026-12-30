
"""
LLM service for Groq API.

Uses the OpenAI-compatible SDK to communicate
with Groq language models.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


class LLMService:
    """Handle requests to the Groq LLM API."""

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        )

        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Check your .env file."
            )

        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.groq.com/openai/v1",
            timeout=60.0,
            max_retries=2
        )

    def chat(self, messages: list[dict]) -> str:
        """
        Send messages to the LLM and return its response.

        The caller controls conversation memory by deciding
        whether to send one message or the full history.
        """

        if not messages:
            raise ValueError("Messages cannot be empty.")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.3
        )

        content = response.choices[0].message.content

        if not content:
            raise RuntimeError("The LLM returned an empty response.")

        return content.strip()
