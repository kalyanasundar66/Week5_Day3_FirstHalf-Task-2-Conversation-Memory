

# Week 5 – Day 3 – First Half – Task 2
# Conversation Memory

## Project Overview

This project demonstrates how Large Language Models (LLMs) handle conversation context and why applications must explicitly maintain conversation history.

LLM API calls are stateless by default. Each independent API request does not automatically remember information from previous requests.

This project implements a reusable Python `Conversation` class that:

- Stores system, user, and assistant messages.
- Maintains conversation history across multiple API calls.
- Sends complete conversation history to the LLM.
- Counts estimated tokens after every completed turn.
- Saves conversation history to a JSON file.
- Loads previously saved conversations.
- Resets conversation history while preserving the system prompt.

The project uses the Groq API through the OpenAI-compatible Python SDK.

## Project Objectives

1. Demonstrate LLM statelessness using two independent API calls.
2. Build a reusable `Conversation` class.
3. Store messages using system, user, and assistant roles.
4. Send complete conversation history with every LLM request.
5. Count conversation tokens after every completed turn.
6. Save conversation history to JSON.
7. Load previously saved conversation history.
8. Verify functionality using automated tests.
9. Implement the bonus `/reset` functionality while preserving the system prompt.
10. Submit the complete six-turn conversation with token counts.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14.10 | Programming language |
| Groq API | LLM inference |
| OpenAI Python SDK | API communication |
| GPT-OSS 120B | Language model |
| tiktoken | Token estimation |
| python-dotenv | Environment variable management |
| JSON | Conversation persistence |
| pytest | Automated testing |

## Project Structure

```text
Conversation Memory/
│
├── conversation_memory/
│   ├── __init__.py
│   ├── conversation.py
│   ├── llm_service.py
│   └── token_counter.py
│
├── tests/
│   └── test_conversation.py
│
├── data/
│   └── conversation.json
│
├── main.py
├── CONVERSATION.md
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

### Important Project Files

| File | Description |
|---|---|
| `main.py` | Runs statelessness, conversation memory, and reset demonstrations |
| `conversation.py` | Implements conversation history management |
| `llm_service.py` | Handles Groq API requests |
| `token_counter.py` | Estimates conversation token usage |
| `conversation.json` | Stores the complete six-turn conversation |
| `CONVERSATION.md` | Human-readable six-turn conversation transcript with token counts |
| `test_conversation.py` | Contains automated tests |
| `requirements.txt` | Lists project dependencies |
| `.env.example` | Provides the environment variable template |

## Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/kalyanasundar66/Week5_Day3_FirstHalf-Task-2-Conversation-Memory.git

cd Week5_Day3_FirstHalf-Task-2-Conversation-Memory
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder with your actual Groq API key.

**Security:** Never commit your actual `.env` file or API key to GitHub. Use `.env.example` to document the required environment variables.

### 6. Run the application

```powershell
python main.py
```

### 7. Run automated tests

```powershell
python -m pytest -v
```

## Implementation Details

### 1. Stateless LLM Demonstration

The first demonstration uses two independent API calls.

**API Call 1**

User:

```text
My name is Arun.
```

Assistant:

```text
Nice to meet you, Arun! How can I assist you today?
```

**API Call 2 – Without Previous History**

User:

```text
What is my name?
```

Assistant:

```text
I don’t have any information about your name.
```

**Observation:**

The second API call contains only the latest user message. It does not include the previous conversation history.

Therefore, the model cannot reliably retrieve the name provided in the first API call.

This demonstrates that conversation memory must be maintained by the application.

### 2. Conversation Class

The `Conversation` class manages conversation history.

Messages are stored using three roles:

- `system` – Defines the assistant's behaviour.
- `user` – Stores user messages.
- `assistant` – Stores assistant responses.

**Example message structure**

```python
[
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    },
    {
        "role": "user",
        "content": "My name is Arun."
    },
    {
        "role": "assistant",
        "content": "Nice to meet you, Arun!"
    }
]
```

**Main methods**

| Method | Description |
|---|---|
| `add_user_message()` | Adds a user message |
| `add_assistant_message()` | Adds an assistant response |
| `get_history()` | Returns a copy of conversation history |
| `get_token_count()` | Estimates conversation tokens |
| `get_turn_count()` | Counts completed user-assistant exchanges |
| `save()` | Saves conversation history to JSON |
| `load()` | Loads previously saved conversation history |
| `reset()` | Clears conversation history while preserving the system prompt |

### 3. Six-Turn Conversation Memory Demonstration

The application conducts six consecutive conversation turns.

The complete conversation history is sent to the LLM after every new user message.

| Turn | User Message | Assistant Result |
|---|---|---|
| 1 | My name is Arun. | Recognizes the user's name |
| 2 | I am learning Python programming. | Recognizes Python as the learning language |
| 3 | I am a beginner programmer. | Recognizes beginner experience level |
| 4 | What is my name? | Your name is Arun. |
| 5 | What programming language am I learning? | You are learning Python. |
| 6 | What is my programming experience level? | You are a beginner programmer. |

**Conversation history growth**

| Turn | Messages Sent to LLM | Total History Messages |
|---|---:|---:|
| 1 | 2 | 3 |
| 2 | 4 | 5 |
| 3 | 6 | 7 |
| 4 | 8 | 9 |
| 5 | 10 | 11 |
| 6 | 12 | 13 |

The system message is included in every request.

The complete history allows the LLM to retrieve information provided in earlier turns.

### 4. Token Counting After Each Turn

The project uses the `tiktoken` library to estimate the number of tokens in the complete conversation history.

Token counting includes:

- Message role tokens.
- Message content tokens.
- Approximate chat-format overhead.

**Verified execution results**

| Turn | History Token Count |
|---|---:|
| 1 | 84 |
| 2 | 112 |
| 3 | 154 |
| 4 | 172 |
| 5 | 192 |
| 6 | 215 |

**Observations**

- Token counts increase as conversation history grows.
- The assistant responses are concise.
- Each completed turn adds messages and tokens to the conversation.
- The complete six-turn conversation contains an estimated 215 tokens.

**Important:** These values are approximate estimates using the `tiktoken` encoding and chat-format overhead. They are not actual token usage reported by the Groq API.

### 5. JSON Conversation Persistence

The conversation is saved to:

```text
data/conversation.json
```

The JSON file stores:

- Model name.
- Saved timestamp.
- Completed turn count.
- Estimated token count.
- Complete conversation message history.

**Example JSON structure**

```json
{
    "model": "openai/gpt-oss-120b",
    "saved_at": "2026-12-30T00:00:00+00:00",
    "turn_count": 1,
    "token_count": 33,
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        },
        {
            "role": "user",
            "content": "My name is Arun."
        },
        {
            "role": "assistant",
            "content": "Nice to meet you, Arun!"
        }
    ]
}
```

The timestamp and token count above are illustrative. Actual values are generated when the application saves a conversation.

**Save operation**

```python
conversation.save("data/conversation.json")
```

**Load operation**

```python
loaded_conversation = Conversation.load(
    "data/conversation.json"
)
```

**Actual execution results**

```text
SAVING CONVERSATION

Completed turns: 6
Final token count: 215

LOADING SAVED CONVERSATION

Loaded turns: 6
Loaded messages: 13
Loaded tokens: 215

JSON save/load verification: SUCCESS
```

The saved conversation was successfully loaded with all 13 messages and six completed turns.

### 6. Bonus – Reset Conversation

The project implements a `reset()` method to clear conversation history while preserving the original system message.

**Implementation**

```python
def reset(self) -> None:
    """
    Clear conversation history while preserving
    the original system message.
    """
    system_message = self.messages[0].copy()
    self.messages = [system_message]
```

**Before reset**

```text
system: You are a helpful AI assistant.
user: My name is Arun.
assistant: Hello Arun!
```

Total messages: 3

**After entering `/reset`**

```text
Conversation reset successfully.

Messages after command: 1
Remaining role: system
Remaining system prompt: You are a helpful AI assistant.
Remaining conversation turns: 0
```

**Expected behaviour**

- All user messages are removed.
- All assistant responses are removed.
- The original system prompt is preserved.
- The conversation turn count returns to zero.

The reset functionality was successfully demonstrated during project execution.

**Implementation note:** The `/reset` command is demonstrated in a separate interactive reset example in `main.py`. The reusable `Conversation.reset()` method performs the actual history clearing.

## Submission – Six-Turn Conversation Transcript

The complete six-turn conversation is included in two formats:

**1. JSON format**

`data/conversation.json`

Contains the model, timestamp, token estimate, turn count, and complete role-based message history.

**2. Markdown format**

`CONVERSATION.md`

Contains the readable conversation transcript, including:

- System prompt.
- All six user messages.
- All six assistant responses.
- Message count after every turn.
- Estimated token count after every turn.

[View the six-turn conversation transcript](CONVERSATION.md)

## Execution Results

### Stateless Demonstration

```text
Configured Groq model: openai/gpt-oss-120b

[API CALL 1]
User: My name is Arun.
Assistant: Nice to meet you, Arun! How can I assist you today?

[API CALL 2 - NO HISTORY]
User: What is my name?
Assistant: I don’t have any information about your name.
```

### Conversation Memory

```text
TURN 1
User: My name is Arun.
Total history messages: 3
History token count (estimated): 84

TURN 2
User: I am learning Python programming.
Total history messages: 5
History token count (estimated): 112

TURN 3
User: I am a beginner programmer.
Total history messages: 7
History token count (estimated): 154

TURN 4
User: What is my name?
Assistant: Your name is Arun.
Total history messages: 9
History token count (estimated): 172

TURN 5
User: What programming language am I learning?
Assistant: You’re learning Python.
Total history messages: 11
History token count (estimated): 192

TURN 6
User: What is my programming experience level?
Assistant: You mentioned you’re a beginner programmer.
Total history messages: 13
History token count (estimated): 215
```

### JSON Persistence

```text
Conversation saved to: data\conversation.json

Completed turns: 6
Final token count: 215

Loaded turns: 6
Loaded messages: 13
Loaded tokens: 215

JSON save/load verification: SUCCESS
```

### Reset Demonstration

```text
BONUS: RESET CONVERSATION

Messages before reset: 3
Conversation turns before reset: 1

Enter /reset to clear conversation history: /reset

Conversation reset successfully.

Messages after command: 1
Remaining role: system
Remaining system prompt: You are a helpful AI assistant.
Remaining conversation turns: 0
```

## Automated Testing

The project uses `pytest` to verify conversation functionality.

**Command**

```powershell
python -m pytest -v
```

**Test cases**

| Test | Purpose |
|---|---|
| `test_conversation_initialization` | Verifies conversation initialization |
| `test_add_user_and_assistant_messages` | Verifies message addition |
| `test_conversation_turn_count` | Verifies completed turn counting |
| `test_token_count` | Verifies conversation token estimation |
| `test_save_and_load_conversation` | Verifies JSON persistence |
| `test_json_structure` | Verifies saved JSON structure |
| `test_token_counter_functions` | Verifies token counting utilities |
| `test_load_missing_file` | Verifies missing-file handling |
| `test_reset_preserves_system_message` | Verifies reset functionality |

**Actual test result**

```text
===================================================== test session starts =====================================================

collected 9 items

tests/test_conversation.py::test_conversation_initialization PASSED
tests/test_conversation.py::test_add_user_and_assistant_messages PASSED
tests/test_conversation.py::test_conversation_turn_count PASSED
tests/test_conversation.py::test_token_count PASSED
tests/test_conversation.py::test_save_and_load_conversation PASSED
tests/test_conversation.py::test_json_structure PASSED
tests/test_conversation.py::test_token_counter_functions PASSED
tests/test_conversation.py::test_load_missing_file PASSED
tests/test_conversation.py::test_reset_preserves_system_message PASSED

===================================================== 9 passed in 1.44s =====================================================
```

**Testing summary**

| Metric | Result |
|---|---:|
| Total tests | 9 |
| Passed | 9 |
| Failed | 0 |
| Success rate | 100% |
| Execution time | 1.44 seconds |

## Error Handling and Validation

The implementation includes:

- API key validation.
- Empty message validation.
- Invalid conversation message validation.
- Missing JSON file handling.
- Invalid JSON structure handling.
- Invalid message role validation.
- Conversation history validation.
- API connection and timeout error handling.
- API rate-limit and HTTP status error handling.

## Key Learnings

Through this project, I learned:

1. LLM API calls are stateless by default.
2. Conversation memory must be implemented by the application.
3. Complete conversation history must be sent to the LLM for contextual responses.
4. Conversation history grows with every exchange.
5. Token estimation helps understand context growth.
6. JSON provides a simple way to persist conversation history.
7. Saved conversations can be restored for continued interaction.
8. A reset operation can clear conversation history while preserving system instructions.
9. Automated tests help verify conversation management and persistence.

## Conclusion

The Conversation Memory project successfully demonstrates the difference between stateless LLM API requests and stateful application-managed conversations.

The implementation maintains complete conversation history, provides contextual responses across six turns, estimates token usage, saves and reloads conversations using JSON, and supports resetting history while preserving the system prompt.

The project includes both JSON and Markdown versions of the six-turn conversation transcript.

All nine automated tests passed, and the live Groq API demonstration completed successfully.

## Author

**Kalyana Sundar**

GitHub: https://github.com/kalyanasundar66

Project: [Week5_Day3_FirstHalf-Task-2-Conversation-Memory](https://github.com/kalyanasundar66/Week5_Day3_FirstHalf-Task-2-Conversation-Memory)

---

**Project Status:** Completed – All 9 automated tests passed.

