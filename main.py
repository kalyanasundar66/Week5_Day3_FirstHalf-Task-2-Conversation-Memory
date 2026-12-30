"""
Task 2: Conversation Memory

Demonstrates:
1. Stateless LLM behaviour.
2. Conversation history management.
3. Full history sent with every LLM call.
4. Token counting after every turn.
5. JSON conversation persistence.
6. Bonus /reset functionality.
"""

from conversation_memory.conversation import Conversation
from conversation_memory.llm_service import LLMService


def demonstrate_statelessness(llm):
    """Demonstrate that independent LLM calls have no memory."""

    print("\n" + "=" * 65)
    print("PART 1: PROVING LLM STATELESSNESS")
    print("=" * 65)

    # First independent API call
    question1 = "My name is Arun."

    print("\n[API CALL 1]")
    response1 = llm.chat([
        {"role": "user", "content": question1}
    ])

    print("User:", question1)
    print("Assistant:", response1)

    # Second independent API call without previous history
    question2 = "What is my name?"

    print("\n[API CALL 2 - NO HISTORY]")
    response2 = llm.chat([
        {"role": "user", "content": question2}
    ])

    print("User:", question2)
    print("Assistant:", response2)

    print("\nObservation:")
    print(
        "The second API call received no previous conversation "
        "history. Therefore, the model cannot reliably remember "
        "the name provided in the first call."
    )


def demonstrate_conversation_memory(llm):
    """Demonstrate conversation memory over six exchanges."""

    print("\n" + "=" * 65)
    print("PART 2: CONVERSATION MEMORY - SIX TURNS")
    print("=" * 65)

    conversation = Conversation(
        system_message=(
            "You are a helpful AI assistant. "
            "Remember information shared by the user "
            "throughout this conversation. "
            "Answer questions using the conversation history. "
            "Keep responses concise, normally within 1-3 sentences. "
            "Answer only what the user asks. "
            "Avoid unnecessary explanations and lengthy tutorials."
        ),
        model=llm.model,
    )

    questions = [
        "My name is Arun.",
        "I am learning Python programming.",
        "I am a beginner programmer.",
        "What is my name?",
        "What programming language am I learning?",
        "What is my programming experience level?",
    ]

    for turn, question in enumerate(questions, start=1):

        print("\n" + "-" * 65)
        print(f"TURN {turn}")
        print("-" * 65)

        # Add current user message
        conversation.add_user_message(question)

        print("User:", question)

        # Send complete conversation history
        full_history = conversation.get_history()

        print("Messages sent to LLM:", len(full_history))

        # Get assistant response
        answer = llm.chat(full_history)

        # Store assistant response
        conversation.add_assistant_message(answer)

        print("Assistant:", answer)

        # Count tokens after each completed exchange
        token_count = conversation.get_token_count()

        print("Total history messages:", len(conversation.messages))
        print("History token count (estimated):", token_count)

    # Save conversation
    print("\n" + "=" * 65)
    print("SAVING CONVERSATION")
    print("=" * 65)

    conversation.save("data/conversation.json")

    print("Completed turns:", conversation.get_turn_count())
    print("Final token count:", conversation.get_token_count())

    # Load saved conversation
    print("\n" + "=" * 65)
    print("LOADING SAVED CONVERSATION")
    print("=" * 65)

    loaded_conversation = Conversation.load(
        "data/conversation.json"
    )

    print("Loaded turns:", loaded_conversation.get_turn_count())
    print("Loaded messages:", len(loaded_conversation.messages))
    print("Loaded tokens:", loaded_conversation.get_token_count())

    print("\nLast assistant response:")
    print(loaded_conversation.messages[-1]["content"])

    # Verify persistence
    if loaded_conversation.messages != conversation.messages:
        raise RuntimeError(
            "Conversation save/load verification failed."
        )

    print("\nJSON save/load verification: SUCCESS")

    return loaded_conversation


def interactive_reset_demo():
    """Demonstrate /reset while preserving the system prompt."""

    print("\n" + "=" * 65)
    print("BONUS: RESET CONVERSATION")
    print("=" * 65)

    conversation = Conversation(
        system_message="You are a helpful AI assistant."
    )

    conversation.add_user_message("My name is Arun.")
    conversation.add_assistant_message("Hello Arun!")

    print("\nMessages before reset:", len(conversation.messages))
    print("Conversation turns before reset:", conversation.get_turn_count())

    print("\nCurrent conversation:")
    for message in conversation.messages:
        print(f"{message['role']}: {message['content']}")

    command = input(
        "\nEnter /reset to clear conversation history: "
    ).strip()

    if command == "/reset":

        conversation.reset()

        print("\nConversation reset successfully.")

    else:

        print("\nReset skipped. Conversation history retained.")

    print("\nMessages after command:", len(conversation.messages))
    print("Remaining role:", conversation.messages[0]["role"])
    print("Remaining system prompt:", conversation.messages[0]["content"])
    print("Remaining conversation turns:", conversation.get_turn_count())

    if command == "/reset":
        assert len(conversation.messages) == 1
        assert conversation.messages[0]["role"] == "system"
        assert conversation.get_turn_count() == 0


def main():
    """Run the complete conversation memory demonstration."""

    print("=" * 65)
    print("WEEK 5 - DAY 3 - FIRST HALF - TASK 2")
    print("CONVERSATION MEMORY")
    print("=" * 65)

    llm = None

    try:

        llm = LLMService()

        print("\nConfigured Groq model:", llm.model)

        # Part 1: Stateless demonstration
        demonstrate_statelessness(llm)

        # Part 2: Stateful conversation demonstration
        demonstrate_conversation_memory(llm)

        # Bonus: Reset demonstration
        interactive_reset_demo()

        print("\n" + "=" * 65)
        print("ALL DEMONSTRATIONS COMPLETED SUCCESSFULLY")
        print("=" * 65)

    except Exception as error:

        print("\nERROR:", error)
        raise

    finally:

        if llm is not None:
            llm.close()


if __name__ == "__main__":
    main()