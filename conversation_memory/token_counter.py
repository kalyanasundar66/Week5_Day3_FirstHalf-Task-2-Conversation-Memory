
"""
Token counting utilities for conversation history.

Uses tiktoken to estimate text and chat-message token counts.
Chat-format overhead is approximate and may differ from API usage.
"""

from typing import Any

import tiktoken


DEFAULT_MODEL = "gpt-4o"
FALLBACK_ENCODING = "o200k_base"


def get_encoding(model: str = DEFAULT_MODEL):
    """
    Return the tokenizer encoding for the specified model.

    Falls back to o200k_base when the model is not recognized.
    """
    if not isinstance(model, str) or not model.strip():
        raise ValueError("Model must be a non-empty string.")

    try:
        return tiktoken.encoding_for_model(model)
    except KeyError:
        return tiktoken.get_encoding(FALLBACK_ENCODING)


def count_tokens(
    text: str,
    model: str = DEFAULT_MODEL,
) -> int:
    """
    Count tokens in a text string.
    """
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    encoding = get_encoding(model)

    return len(encoding.encode(text))


def count_message_tokens(
    messages: list[dict[str, Any]],
    model: str = DEFAULT_MODEL,
) -> int:
    """
    Estimate tokens in a complete conversation history.

    Includes role tokens, content tokens and approximate
    chat-format overhead.

    Note:
        This is an estimate, not the exact token usage
        reported by an LLM API.
    """
    if not isinstance(messages, list):
        raise TypeError("Messages must be a list.")

    encoding = get_encoding(model)

    total_tokens = 3  # Approximate assistant reply overhead

    for index, message in enumerate(messages):

        if not isinstance(message, dict):
            raise ValueError(
                f"Message at index {index} must be a dictionary."
            )

        role = message.get("role")
        content = message.get("content")

        if not isinstance(role, str) or not role:
            raise ValueError(
                f"Message at index {index} has an invalid role."
            )

        if not isinstance(content, str):
            raise ValueError(
                f"Message at index {index} has invalid content."
            )

        total_tokens += 3  # Approximate per-message overhead

        total_tokens += len(encoding.encode(role))
        total_tokens += len(encoding.encode(content))

    return total_tokens
