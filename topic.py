import json
from datetime import datetime
from pathlib import Path

from engine import ask, check_prompt_safety


ROLE = """
You are an intelligent AI learning assistant.

Teach the given topic in a clear, organized, and student-friendly way.
Follow the selected learning level and output language strictly.
Use correct information and simple explanations.
Give practical, relevant real-world examples.
For MCQs, provide four options and clearly identify the correct answer.
"""


def save_results(results):
    """Automatically save results in output.json."""

    output_file = Path(__file__).resolve().parent / "output.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print("\n[Saved to output.json]")


def run():
    print("\n======================================")
    print("       SMART AI LEARNING ASSISTANT")
    print("======================================")

    # Step 1: Enter topic
    topic = input("\nEnter your topic: ").strip()

    if not topic:
        print("Please enter a topic.")
        return

    # Step 2: Safety check
    if not check_prompt_safety(topic):
        return

    # Step 3: Select learning level
    print("\nChoose learning level:")
    print("1. Beginner")
    print("2. Intermediate")
    print("3. Advanced")

    level_choice = input("Enter choice (1-3): ").strip()

    levels = {
        "1": "Beginner",
        "2": "Intermediate",
        "3": "Advanced"
    }

    if level_choice not in levels:
        print("Invalid choice. Please run the program again.")
        return

    level = levels[level_choice]

    # Step 4: Select language
    print("\nChoose output language:")
    print("1. English")
    print("2. Hindi")
    print("3. Hinglish")

    language_choice = input("Enter choice (1-3): ").strip()

    languages = {
        "1": "English",
        "2": "Hindi",
        "3": "Hinglish"
    }

    if language_choice not in languages:
        print("Invalid choice. Please run the program again.")
        return

    language = languages[language_choice]

    # Step 5: Prepare JSON output
    results = {
        "topic": topic,
        "level": level,
        "language": language,
        "generated_at": datetime.now().astimezone().isoformat(),
        "sections": {},
        "temperature_comparison": {}
    }

    save_results(results)

    # Step 6: Generate learning material
    sections = [
        (
            "explanation",
            "TOPIC EXPLANATION",
            "Explain the topic step by step with definitions and key concepts."
        ),
        (
            "examples",
            "REAL-WORLD EXAMPLES",
            "Give five real-world examples and explain each one."
        ),
        (
            "applications",
            "APPLICATIONS",
            "Explain the practical uses and applications of this topic."
        ),
        (
            "mcqs",
            "MULTIPLE-CHOICE QUESTIONS",
            "Create five MCQs. Each must have four options and the correct answer."
        ),
        (
            "summary",
            "SUMMARY",
            "Provide a short summary with the most important points."
        )
    ]

    for key, title, task in sections:
        print("\n" + "=" * 45)
        print(title)
        print("=" * 45)

        prompt = f"""
Topic: {topic}
Learning level: {level}
Output language: {language}

Task: {task}

Instructions:
- Follow the selected level and language.
- Keep the content accurate and well organized.
- Explain technical terms in simple language where appropriate.
"""

        answer = ask(
            ROLE,
            prompt,
            temperature=0.3,
            num_predict=800
        )

        if answer:
            print(answer)
            results["sections"][key] = answer
        else:
            print("This section could not be generated.")
            results["sections"][key] = ""

        save_results(results)

    # Step 7: Temperature comparison
    print("\n" + "=" * 45)
    print("TEMPERATURE COMPARISON")
    print("=" * 45)

    temperatures = [0.2, 0.5, 0.7, 1.0]

    for temp in temperatures:
        print(f"\n--- Temperature: {temp} ---")

        prompt = f"""
Explain {topic} in 3 to 5 sentences.
Learning level: {level}
Output language: {language}

Keep the explanation relevant, clear, and appropriate for the level.
"""

        answer = ask(
            ROLE,
            prompt,
            temperature=temp,
            num_predict=200
        )

        if answer:
            print(answer)
            results["temperature_comparison"][str(temp)] = answer
        else:
            print("This comparison could not be generated.")
            results["temperature_comparison"][str(temp)] = ""

        save_results(results)

    print("\n======================================")
    print("ALL TASKS COMPLETED!")
    print("Your answers are saved in output.json")
    print("======================================")


if __name__ == "__main__":
    run()
