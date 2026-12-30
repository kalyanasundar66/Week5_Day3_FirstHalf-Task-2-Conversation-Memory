
"""
Conversation memory management.

Stores conversation messages, counts tokens,
and supports saving, loading and resetting conversation history.
"""

import json
from pathlib import Path
from datetime import datetime, timezone
from typing import Any

from conversation_memory.token_counter import count_message_tokens


class Conversation:
    """Manage conversation history and persistent memory."""

    def __init__(
        self,
        system_message: str = "You are a helpful AI assistant.",
        model: str = "gpt-4o",
    ) -> None:
        if not isinstance(system_message, str) or not system_message.strip():
            raise ValueError("System message must be a non-empty string.")

        if not isinstance(model, str) or not model.strip():
            raise ValueError("Model must be a non-empty string.")

        self.model = model

        self.messages: list[dict[str, str]] = [
            {
                "role": "system",
                "content": system_message,
            }
        ]

    @staticmethod
    def _validate_content(content: str) -> None:
        """Validate message content."""
        if not isinstance(content, str) or not content.strip():
            raise ValueError("Message content must be a non-empty string.")

    def add_user_message(self, content: str) -> None:
        """Add a user message to conversation history."""
        self._validate_content(content)

        self.messages.append({
            "role": "user",
            "content": content,
        })

    def add_assistant_message(self, content: str) -> None:
        """Add an assistant response to conversation history."""
        self._validate_content(content)

        self.messages.append({
            "role": "assistant",
            "content": content,
        })

    def get_history(self) -> list[dict[str, str]]:
        """Return a copy of the complete conversation history."""
        return [message.copy() for message in self.messages]

    def get_token_count(self) -> int:
        """Count tokens in the complete conversation history."""
        return count_message_tokens(
            self.messages,
            model=self.model,
        )

    def get_turn_count(self) -> int:
        """Return the number of completed user-assistant exchanges."""
        user_count = sum(
            1
            for message in self.messages
            if message["role"] == "user"
        )

        assistant_count = sum(
            1
            for message in self.messages
            if message["role"] == "assistant"
        )

        return min(user_count, assistant_count)

    def reset(self) -> None:
        """
        Clear conversation history while preserving
        the original system message.
        """
        system_message = self.messages[0].copy()

        self.messages = [system_message]

    def save(
        self,
        file_path: str = "data/conversation.json",
    ) -> None:
        """Save conversation history and metadata to a JSON file."""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "model": self.model,
            "saved_at": datetime.now(timezone.utc).isoformat(),
            "turn_count": self.get_turn_count(),
            "token_count": self.get_token_count(),
            "messages": self.messages,
        }

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )

        print(f"Conversation saved to: {path}")

    @classmethod
    def load(
        cls,
        file_path: str = "data/conversation.json",
    ) -> "Conversation":
        """Load and validate an existing conversation from JSON."""
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Conversation file not found: {path}"
            )

        with path.open("r", encoding="utf-8") as file:
            data: Any = json.load(file)

        if not isinstance(data, dict):
            raise ValueError(
                "Invalid conversation file: expected a JSON object."
            )

        messages = data.get("messages")

        if not isinstance(messages, list) or not messages:
            raise ValueError(
                "Invalid conversation message history."
            )

        # Validate each message before accessing its fields.
        for message in messages:
            if not isinstance(message, dict):
                raise ValueError(
                    "Each conversation message must be an object."
                )

            if message.get("role") not in {
                "system",
                "user",
                "assistant",
            }:
                raise ValueError(
                    "Invalid conversation message role."
                )

            if not isinstance(message.get("content"), str):
                raise ValueError(
                    "Conversation message content must be a string."
                )

        # The first message must be the system prompt.
        if messages[0]["role"] != "system":
            raise ValueError(
                "Conversation must start with a system message."
            )

        # Only one system message is allowed.
        system_count = sum(
            1
            for message in messages
            if message["role"] == "system"
        )

        if system_count != 1:
            raise ValueError(
                "Conversation must contain exactly one system message."
            )

        model = data.get("model", "gpt-4o")

        if not isinstance(model, str) or not model.strip():
            raise ValueError(
                "Invalid conversation model."
            )

        conversation = cls(
            system_message=messages[0]["content"],
            model=model,
        )

        conversation.messages = [
            message.copy()
            for message in messages
        ]

        return conversation
