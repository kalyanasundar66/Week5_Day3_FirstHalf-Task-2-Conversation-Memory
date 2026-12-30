
"""
Token counting utilities for conversation history.
"""

import tiktoken


def get_encoding(model: str = "gpt-4o"):
    """
    Return the tokenizer encoding for the specified model.
    Falls back to o200k_base if the model is not recognized.
    """
    try:
        return tiktoken.encoding_for_model(model)
    except KeyError:
        return tiktoken.get_encoding("o200k_base")


def count_tokens(text: str, model: str = "gpt-4o") -> int:
    """
    Count tokens in a text string.
    """
    encoding = get_encoding(model)
    return len(encoding.encode(text))


def count_message_tokens(
    messages: list[dict],
    model: str = "gpt-4o"
) -> int:
    """
    Count tokens in complete conversation history.

    Includes message role and content tokens, plus an
    approximate chat-format overhead.
    """

    encoding = get_encoding(model)

    total_tokens = 3  # Approximate assistant reply overhead

    for message in messages:
        total_tokens += 3  # Approximate per-message overhead

        role = message.get("role", "")
        content = message.get("content", "")

        total_tokens += len(encoding.encode(role))
        total_tokens += len(encoding.encode(str(content)))

    return total_tokens
