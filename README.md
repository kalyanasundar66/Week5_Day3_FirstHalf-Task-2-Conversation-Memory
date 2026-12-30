# Week 5 – Day 3 – Second Half – Task 2
# Conversation Memory

## Project Overview

This project demonstrates how Large Language Models (LLMs) manage conversation context and why conversation history must be explicitly maintained by an application.

LLM API calls are stateless by default. Each independent request does not automatically remember previous requests.

This project implements a Python `Conversation` class that stores conversation messages, sends complete message history to the LLM, counts tokens after every turn, and supports saving and loading conversations using JSON.

## Objectives

- Demonstrate LLM statelessness using two independent API calls.
- Build a reusable Conversation class.
- Store messages using system, user, and assistant roles.
- Send complete conversation history with every LLM request.
- Count history tokens after every completed turn.
- Save conversation history to a JSON file.
- Load previously saved conversations.
- Verify functionality using automated tests.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14.10 | Programming language |
| Groq API | LLM inference |
| OpenAI Python SDK | API communication |
| GPT-OSS 120B | Language model |
| tiktoken | Token counting |
| python-dotenv | Environment variable management |
| JSON | Conversation persistence |
| pytest | Automated testing |

## Project Structure

```text
Conversation_Memory/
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
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Conversation_Memory
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Never commit your actual API key.

### 5. Run the project

```bash
python main.py
```

### 6. Run automated tests

```bash
python -m pytest -v
```

## Implementation Details

### 1. Stateless LLM Demonstration

The first demonstration uses two separate API calls.

**API Call 1**

User:

```text
My name is Arun.
```

Assistant:

```text
Nice to meet you, Arun!
```

**API Call 2 – Without History**

User:

```text
What is my name?
```

Assistant:

```text
I don't have any information about your name.
```

**Observation:**

The second request contains no previous messages. Therefore, the model cannot reliably retrieve the name provided in the first request.

### 2. Conversation Class

The `Conversation` class manages conversation history.

Messages are stored in the following format:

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

Main methods:

| Method | Description |
|---|---|
| `add_user_message()` | Adds user messages |
| `add_assistant_message()` | Adds assistant responses |
| `get_history()` | Returns conversation history |
| `get_token_count()` | Counts history tokens |
| `get_turn_count()` | Counts completed exchanges |
| `save()` | Saves history to JSON |
| `load()` | Restores history from JSON |

### 3. Six-Turn Conversation Memory Demonstration

The model receives the complete conversation history on every API request.

| Turn | User Message | Assistant Response / Result |
|---|---|---|
| 1 | My name is Arun. | Recognized Arun |
| 2 | I am learning Python programming. | Recognized Python |
| 3 | I am a beginner programmer. | Recognized beginner level |
| 4 | What is my name? | Your name is Arun. |
| 5 | What programming language am I learning? | You are learning Python. |
| 6 | What is my programming experience level? | You are a beginner programmer. |

### 4. Token Counts After Each Turn

The following values were recorded during the actual execution.

| Turn | History Token Count |
|---|---:|
| 1 | 58 |
| 2 | 171 |
| 3 | 1,931 |
| 4 | 1,949 |
| 5 | 1,972 |
| 6 | 1,999 |

**Observation:**

Token counts increase as conversation history grows.

Turn 3 generated a particularly long assistant response, resulting in a significant increase in token count.

Note: These are approximate conversation-history counts using the GPT-4o tokenizer and estimated message-format overhead. They are not actual Groq API usage figures.

### 5. JSON Persistence

Conversation history is saved in:

```text
data/conversation.json
```

The JSON file contains:

- Model name
- Saved timestamp
- Completed turn count
- Token count
- Complete message history

Example:

```json
{
    "model": "gpt-4o",
    "turn_count": 1,
    "token_count": 33,
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        },
        {
            "role": "user",
            "content": "My name is Arun"
        },
        {
            "role": "assistant",
            "content": "Nice to meet you, Arun!"
        }
    ]
}
```

The example illustrates the JSON structure from the initial persistence test. The final execution saves the six-turn conversation.

## Execution Results

### Stateless Demonstration

```text
[API CALL 1]
User: My name is Arun.
Assistant: Nice to meet you, Arun!

[API CALL 2 - NO HISTORY]
User: What is my name?
Assistant: I don't have any information about your name.
```

### Conversation Memory

```text
Completed