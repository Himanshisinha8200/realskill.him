t topic:
        returnfrom engine import ask


def run():
    topic = input("Topic: ").strip()

    if no

    levels = {
        "1": "beginner",
        "2": "intermediate",
        "3": "advanced"
    }

    choice = input("1 Beginner, 2 Intermediate, 3 Advanced: ")

    level = levels.get(choice.strip(), "beginner")

    prompt = (
        f"Explain {topic} to a {level} learner. "
        "Give a definition, one everyday example and "
        "two applications. Use under 120 words."
    )

    print(ask("You teach with clear examples.", prompt))


if __name__ == "__main__":
    run()