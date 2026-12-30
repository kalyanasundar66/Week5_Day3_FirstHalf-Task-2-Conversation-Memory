
import json

from conversation_memory.conversation import Conversation
from conversation_memory.token_counter import (
    count_tokens,
    count_message_tokens
)


def test_conversation_initialization():
    conversation = Conversation()

    assert len(conversation.messages) == 1
    assert conversation.messages[0]["role"] == "system"


def test_add_user_and_assistant_messages():
    conversation = Conversation()

    conversation.add_user_message("My name is Arun")
    conversation.add_assistant_message("Hello Arun!")

    assert len(conversation.messages) == 3
    assert conversation.messages[1]["role"] == "user"
    assert conversation.messages[2]["role"] == "assistant"


def test_conversation_turn_count():
    conversation = Conversation()

    conversation.add_user_message("Hello")
    conversation.add_assistant_message("Hi!")

    conversation.add_user_message("How are you?")
    conversation.add_assistant_message("I am fine.")

    assert conversation.get_turn_count() == 2


def test_token_count():
    conversation = Conversation()

    conversation.add_user_message("My name is Arun")
    conversation.add_assistant_message("Hello Arun!")

    assert conversation.get_token_count() > 0


def test_save_and_load_conversation(tmp_path):
    conversation = Conversation()

    conversation.add_user_message("My name is Arun")
    conversation.add_assistant_message("Hello Arun!")

    file_path = tmp_path / "conversation.json"

    conversation.save(str(file_path))

    loaded = Conversation.load(str(file_path))

    assert loaded.get_turn_count() == 1
    assert loaded.messages == conversation.messages


def test_json_structure(tmp_path):
    conversation = Conversation()

    conversation.add_user_message("I am learning Python")
    conversation.add_assistant_message("Great!")

    file_path = tmp_path / "conversation.json"

    conversation.save(str(file_path))

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert "messages" in data
    assert "token_count" in data
    assert "turn_count" in data
    assert data["messages"][0]["role"] == "system"


def test_token_counter_functions():
    assert count_tokens("My name is Arun") > 0

    messages = [
        {"role": "system", "content": "You are helpful."},
        {"role": "user", "content": "Hello"}
    ]

    assert count_message_tokens(messages) > 0


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    try:
        Conversation.load(str(file_path))
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        assert True

import json

from conversation_memory.conversation import Conversation
from conversation_memory.token_counter import (
    count_tokens,
    count_message_tokens
)


def test_conversation_initialization():
    conversation = Conversation()

    assert len(conversation.messages) == 1
    assert conversation.messages[0]["role"] == "system"


def test_add_user_and_assistant_messages():
    conversation = Conversation()

    conversation.add_user_message("My name is Arun")
    conversation.add_assistant_message("Hello Arun!")

    assert len(conversation.messages) == 3
    assert conversation.messages[1]["role"] == "user"
    assert conversation.messages[2]["role"] == "assistant"


def test_conversation_turn_count():
    conversation = Conversation()

    conversation.add_user_message("Hello")
    conversation.add_assistant_message("Hi!")

    conversation.add_user_message("How are you?")
    conversation.add_assistant_message("I am fine.")

    assert conversation.get_turn_count() == 2


def test_token_count():
    conversation = Conversation()

    conversation.add_user_message("My name is Arun")
    conversation.add_assistant_message("Hello Arun!")

    assert conversation.get_token_count() > 0


def test_save_and_load_conversation(tmp_path):
    conversation = Conversation()

    conversation.add_user_message("My name is Arun")
    conversation.add_assistant_message("Hello Arun!")

    file_path = tmp_path / "conversation.json"

    conversation.save(str(file_path))

    loaded = Conversation.load(str(file_path))

    assert loaded.get_turn_count() == 1
    assert loaded.messages == conversation.messages


def test_json_structure(tmp_path):
    conversation = Conversation()

    conversation.add_user_message("I am learning Python")
    conversation.add_assistant_message("Great!")

    file_path = tmp_path / "conversation.json"

    conversation.save(str(file_path))

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert "messages" in data
    assert "token_count" in data
    assert "turn_count" in data
    assert data["messages"][0]["role"] == "system"


def test_token_counter_functions():
    assert count_tokens("My name is Arun") > 0

    messages = [
        {"role": "system", "content": "You are helpful."},
        {"role": "user", "content": "Hello"}
    ]

    assert count_message_tokens(messages) > 0


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    try:
        Conversation.load(str(file_path))
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        assert True
