
"""
LLM service for Groq API.

Uses the OpenAI-compatible SDK to communicate
with Groq language models.
"""

import os
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    RateLimitError,
)


# Load environment variables from .env
load_dotenv()


class LLMService:
    """Handle requests to the Groq LLM API."""

    def __init__(self) -> None:

        self.api_key = os.getenv("GROQ_API_KEY")

        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b",
        )

        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. "
                "Please configure it in your .env file."
            )

        if not self.model.strip():
            raise ValueError(
                "GROQ_MODEL cannot be empty."
            )

        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.groq.com/openai/v1",
            timeout=60.0,
            max_retries=2,
        )

    def chat(
        self,
        messages: list[dict[str, Any]],
    ) -> str:
        """
        Send conversation messages to Groq.

        The caller decides whether to send only the latest
        message or the complete conversation history.
        """

        if not isinstance(messages, list) or not messages:
            raise ValueError(
                "Messages must be a non-empty list."
            )

        # Validate message structure.
        for index, message in enumerate(messages):

            if not isinstance(message, dict):
                raise ValueError(
                    f"Message {index} must be a dictionary."
                )

            if message.get("role") not in {
                "system",
                "user",
                "assistant",
            }:
                raise ValueError(
                    f"Message {index} has an invalid role."
                )

            if not isinstance(message.get("content"), str):
                raise ValueError(
                    f"Message {index} content must be a string."
                )

        try:

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,
            )

            if not response.choices:
                raise RuntimeError(
                    "The LLM returned no response choices."
                )

            content = response.choices[0].message.content

            if not isinstance(content, str) or not content.strip():
                raise RuntimeError(
                    "The LLM returned an empty response."
                )

            return content.strip()

        except RateLimitError as error:
            raise RuntimeError(
                "Groq API rate limit reached. "
                "Please try again later."
            ) from error

        except APITimeoutError as error:
            raise RuntimeError(
                "Groq API request timed out."
            ) from error

        except APIConnectionError as error:
            raise RuntimeError(
                "Could not connect to Groq API. "
                "Check your internet connection."
            ) from error

        except APIStatusError as error:
            raise RuntimeError(
                f"Groq API returned HTTP {error.status_code}."
            ) from error

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self.client.close()
