
"""
Conversation memory management.

Stores conversation messages, counts tokens,
and supports saving/loading conversation history.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

from conversation_memory.token_counter import count_message_tokens


class Conversation:
    """Manage conversation history and persistent memory."""

    def __init__(
        self,
        system_message: str = "You are a helpful AI assistant.",
        model: str = "gpt-4o"
    ):
        self.model = model

        self.messages = [
            {
                "role": "system",
                "content": system_message
            }
        ]

    def add_user_message(self, content: str) -> None:
        """Add a user message to conversation history."""

        self.messages.append({
            "role": "user",
            "content": content
        })

    def add_assistant_message(self, content: str) -> None:
        """Add an assistant response to conversation history."""

        self.messages.append({
            "role": "assistant",
            "content": content
        })

    def get_history(self) -> list[dict]:
        """Return the complete conversation history."""

        return self.messages.copy()

    def get_token_count(self) -> int:
        """Count tokens in the complete conversation history."""

        return count_message_tokens(
            self.messages,
            self.model
        )

    def get_turn_count(self) -> int:
        """Return the number of completed user-assistant exchanges."""

        user_count = sum(
            1 for message in self.messages
            if message["role"] == "user"
        )

        assistant_count = sum(
            1 for message in self.messages
            if message["role"] == "assistant"
        )

        return min(user_count, assistant_count)

    def save(self, file_path: str = "data/conversation.json") -> None:
        """Save conversation history to a JSON file."""

        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "model": self.model,
            "saved_at": datetime.now(timezone.utc).isoformat(),
            "turn_count": self.get_turn_count(),
            "token_count": self.get_token_count(),
            "messages": self.messages
        }

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print(f"Conversation saved to: {path}")

    @classmethod
    def load(cls, file_path: str = "data/conversation.json"):
        """Load an existing conversation from a JSON file."""

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Conversation file not found: {path}"
            )

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        conversation = cls(
            system_message="You are a helpful AI assistant.",
            model=data.get("model", "gpt-4o")
        )

        messages = data.get("messages")

        if not isinstance(messages, list):
            raise ValueError("Invalid conversation message history.")

        if not messages or messages[0].get("role") != "system":
            raise ValueError("Conversation must start with a system message.")

        for message in messages:
            if (
                not isinstance(message, dict)
                or message.get("role") not in {
                    "system", "user", "assistant"
                }
                or not isinstance(message.get("content"), str)
            ):
                raise ValueError("Invalid conversation message format.")

        conversation.messages = messages

        return conversation
