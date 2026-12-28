from engine import ask


ROLE = """
You are an intelligent AI learning assistant.
Teach the given topic in a clear and organized way.
Follow the selected level and language strictly.
Complete every requested section.
"""


def run():

    print("\n===================================")
    print("       SMART AI LEARNING SYSTEM")
    print("===================================")

    # STEP 1: Topic
    topic = input("\nEnter Topic: ").strip()

    if not topic:
        print("Topic cannot be empty!")
        return

    # STEP 2: Learning Level
    print("\nSelect Learning Level:")
    print("1. Beginner")
    print("2. Intermediate")
    print("3. Advanced")

    levels = {
        "1": "Beginner",
        "2": "Intermediate",
        "3": "Advanced"
    }

    level = levels.get(input("Enter choice: ").strip())

    if not level:
        print("Invalid level!")
        return

    # STEP 3: Language
    print("\nSelect Language:")
    print("1. Hindi")
    print("2. English")
    print("3. Hinglish")

    languages = {
        "1": "Hindi",
        "2": "English",
        "3": "Hinglish"
    }

    language = languages.get(input("Enter choice: ").strip())

    if not language:
        print("Invalid language!")
        return

    print("\n===================================")
    print("       GENERATING YOUR LESSON")
    print("===================================")

    # STEP 4: Automatic complete learning package
    sections = [
        (
            "1. TOPIC EXPLANATION",
            "Explain the topic with definition, "
            "important concepts and easy examples."
        ),
        (
            "2. REAL-WORLD EXAMPLES",
            "Give 5 practical real-world examples "
            "and explain their uses."
        ),
        (
            "3. APPLICATIONS",
            "Explain 5 important applications of this topic."
        ),
        (
            "4. FIVE MULTIPLE CHOICE QUESTIONS",
            "Create exactly 5 MCQs with four options "
            "A, B, C, D. Give correct answers and "
            "short explanations."
        ),
        (
            "5. TOPIC SUMMARY",
            "Give a short summary with 5 key points "
            "and a conclusion."
        )
    ]

    for title, task in sections:

        print("\n" + "=" * 50)
        print(title)
        print("=" * 50)

        prompt = f"""
        Topic: {topic}
        Learning Level: {level}
        Language: {language}

        Task: {task}

        Instructions:
        - Use the selected language only.
        - Match the selected learning level.
        - Give accurate information.
        - Use headings and bullet points.
        - Explain clearly and completely.
        """

        answer = ask(
            ROLE,
            prompt,
            temperature=0.3,
            num_predict=800
        )

        print(answer if answer else "Response unavailable.")

    # STEP 5: Temperature comparison
    print("\n" + "=" * 50)
    print("6. TEMPERATURE SETTINGS COMPARISON")
    print("=" * 50)

    for temp in [0.2, 0.5, 0.7, 1.0]:

        print(f"\n--- Temperature: {temp} ---")

        prompt = f"""
        Explain {topic} in approximately 40 words.
        Include one example.

        Level: {level}
        Language: {language}

        Explain naturally using this sampling temperature.
        """

        answer = ask(
            ROLE,
            prompt,
            temperature=temp,
            num_predict=200
        )

        print(answer if answer else "Response unavailable.")

    print("\n===================================")
    print("       LEARNING COMPLETED!")
    print("===================================")


if __name__ == "__main__":
    run()


import ollama

# -------------------------------
# CHATBOT CONFIGURATION
# -------------------------------

MODEL = "llama3.2:1b"
CONTEXT_SIZE = 4096
MAX_OUTPUT = 512

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer questions in simple language.
Remember the previous conversation.
Understand follow-up questions.
Give beginner-friendly explanations.
"""

# Store conversation history
conversation_history = []


# -------------------------------
# MANAGE CONTEXT WINDOW
# -------------------------------

def manage_context():

    global conversation_history

    # Approximate context budget.
    # Keep space for system prompt and AI response.
    MAX_HISTORY_CHARS = 10000

    total_chars = sum(
        len(message["content"])
        for message in conversation_history
    )

    # Remove oldest messages when history becomes too large
    while total_chars > MAX_HISTORY_CHARS and conversation_history:

        removed = conversation_history.pop(0)

        total_chars -= len(removed["content"])


# -------------------------------
# ASK AI
# -------------------------------

def ask_ai(question):

    # Add user question
    conversation_history.append({
        "role": "user",
        "content": question
    })

    # Manage context size
    manage_context()

    # Prepare messages
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + conversation_history

    # Send messages to Ollama
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        options={
            "num_ctx": CONTEXT_SIZE,
            "num_predict": MAX_OUTPUT,
            "temperature": 0.7
        }
    )

    # Get AI response
    answer = response["message"]["content"]

    # Save AI response
    conversation_history.append({
        "role": "assistant",
        "content": answer
    })

    # Manage history again
    manage_context()

    return answer


# -------------------------------
# MAIN CHATBOT
# -------------------------------

def main():

    print("\n================================")
    print("     OLLAMA AI CHATBOT")
    print("================================")

    print("Model:", MODEL)
    print("Context Window:", CONTEXT_SIZE, "tokens")

    print("\nCommands:")
    print("Type 'exit' to close chatbot")
    print("Type 'reset' to clear conversation")

    while True:

        question = input("\nYou: ").strip()

        if not question:
            continue

        if question.lower() == "exit":
            print("Chatbot closed. Goodbye!")
            break

        if question.lower() == "reset":

            conversation_history.clear()

            print("Conversation history cleared!")
            continue

        try:

            print("\nAI is thinking...")

            answer = ask_ai(question)

            print("\nAI:", answer)

        except Exception as error:

            print("\nError:", error)
            print("Check whether Ollama is running.")


# -------------------------------
# RUN PROGRAM
# -------------------------------

if __name__ == "__main__":
    main()