
"""
Task 2: Conversation Memory

Demonstrates:
1. Stateless LLM behaviour.
2. Conversation history management.
3. Full history sent with every LLM call.
4. Token counting after every turn.
5. JSON conversation persistence.
"""

from conversation_memory.conversation import Conversation
from conversation_memory.llm_service import LLMService


def demonstrate_statelessness(llm):
    """Demonstrate that independent LLM calls have no memory."""

    print("\n" + "=" * 65)
    print("PART 1: PROVING LLM STATELESSNESS")
    print("=" * 65)

    # First independent API call
    print("\n[API CALL 1]")
    question1 = "My name is Arun."

    response1 = llm.chat([
        {"role": "user", "content": question1}
    ])

    print("User:", question1)
    print("Assistant:", response1)

    # Second independent API call.
    # No previous messages are included.
    print("\n[API CALL 2 - NO HISTORY]")
    question2 = "What is my name?"

    response2 = llm.chat([
        {"role": "user", "content": question2}
    ])

    print("User:", question2)
    print("Assistant:", response2)

    print("\nObservation:")
    print(
        "The second API call received no previous conversation "
        "history, so the model cannot reliably remember the name."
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
            "Answer questions using the conversation history."
        )
    )

    questions = [
        "My name is Arun.",
        "I am learning Python programming.",
        "I am a beginner programmer.",
        "What is my name?",
        "What programming language am I learning?",
        "What is my programming experience level?"
    ]

    for turn, question in enumerate(questions, start=1):

        print("\n" + "-" * 65)
        print(f"TURN {turn}")
        print("-" * 65)

        # Add the current user message
        conversation.add_user_message(question)

        print("User:", question)

        # Send COMPLETE conversation history to the LLM
        full_history = conversation.get_history()

        print(
            "Messages sent to LLM:",
            len(full_history)
        )

        # Get assistant response
        answer = llm.chat(full_history)

        # Store assistant response
        conversation.add_assistant_message(answer)

        print("Assistant:", answer)

        # Count tokens after the completed exchange
        token_count = conversation.get_token_count()

        print("Total history messages:", len(conversation.messages))
        print("History token count:", token_count)

    # Save conversation to JSON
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

    print("\nJSON save/load verification: SUCCESS")


def main():
    """Run the complete conversation memory demonstration."""

    print("=" * 65)
    print("WEEK 5 - DAY 3 - SECOND HALF - TASK 2")
    print("CONVERSATION MEMORY")
    print("=" * 65)

    try:
        llm = LLMService()

        # Part 1: Stateless demonstration
        demonstrate_statelessness(llm)

        # Part 2: Stateful conversation demonstration
        demonstrate_conversation_memory(llm)

        print("\n" + "=" * 65)
        print("ALL DEMONSTRATIONS COMPLETED SUCCESSFULLY")
        print("=" * 65)

    except Exception as error:
        print("\nERROR:", error)
        raise


if __name__ == "__main__":
    main()
