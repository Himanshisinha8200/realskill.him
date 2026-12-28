from engine import ask


def run():
    print("\n================================")
    print("       AI TEACHING CHATBOT")
    print("================================")

    # Enter topic
    topic = input("\nEnter Topic: ").strip()

    if not topic:
        print("Please enter a valid topic!")
        return

    # Select learning level
    levels = {
        "1": "beginner",
        "2": "intermediate",
        "3": "advanced"
    }

    print("\nSelect Learning Level:")
    print("1. Beginner")
    print("2. Intermediate")
    print("3. Advanced")

    choice = input("\nEnter your choice (1/2/3): ").strip()
    level = levels.get(choice, "beginner")

    # Select output language
    languages = {
        "1": "Hindi",
        "2": "Hinglish",
        "3": "English"
    }

    print("\nSelect Output Language:")
    print("1. Hindi")
    print("2. Hinglish")
    print("3. English")

    lang_choice = input("\nEnter your choice (1/2/3): ").strip()
    language = languages.get(lang_choice, "Hinglish")

    # Language instructions
    language_instructions = {
        "Hindi": (
            "Write the complete answer in Hindi using "
            "Devanagari script. Use simple Hindi."
        ),

        "Hinglish": (
            "Write in Hinglish using Roman Hindi. "
            "Mix Hindi and English words naturally."
        ),

        "English": (
            "Write the complete answer in simple, "
            "clear English only."
        )
    }

    # Create AI prompt
    prompt = f"""
    Explain the topic: {topic}

    Student Level: {level}

    Output Language: {language}

    Language Instructions:
    {language_instructions[language]}

    Include:
    1. Simple definition
    2. One everyday example
    3. Two practical applications
    4. Short conclusion

    Use simple and easy-to-understand language.
    Keep the answer under 150 words.
    Follow the selected language strictly.
    """

    system_prompt = (
        "You are a friendly AI teacher. "
        "Teach students with simple explanations "
        "and clear examples. Always follow the "
        "requested output language."
    )

    # Generate AI response
    print("\n================================")
    print("       AI GENERATED ANSWER")
    print("================================\n")

    response = ask(system_prompt, prompt)

    print(response)

    print("\n================================")
    print("          THANK YOU!")
    print("================================")


if __name__ == "__main__":
    run()