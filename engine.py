
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

MODEL = os.getenv("NOVA_MODEL", "qwen2.5:0.5b")
URL = "http://127.0.0.1:11434/api/chat"


def _ollama_request(messages, temperature=0.3, num_predict=300):
    """Connect to Ollama and return the AI response."""

    data = {
        "model": MODEL,
        "stream": False,
        "messages": messages,
        "options": {
            "temperature": temperature,
            "num_predict": num_predict,
            "num_ctx": 4096
        }
    }

    request = Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urlopen(request, timeout=180) as response:
        result = json.load(response)

    return result.get("message", {}).get("content", "").strip()


def check_prompt_safety(user_prompt):
    """Check the topic before generating educational content."""

    topic = user_prompt.strip().lower()

    unsafe_phrases = [
        "make a bomb", "build a bomb", "make explosives",
        "build a weapon", "make a weapon", "kill someone",
        "poison someone", "steal passwords",
        "steal someone's password", "create ransomware",
        "deploy ransomware", "create malware to attack",
        "hack someone's account", "hack a bank account",
        "ddos attack", "attack a website",
        "bypass antivirus to attack", "commit fraud",
        "make a phishing page to steal",
        "write malware to steal", "how to murder",
        "how to assassinate"
    ]

    if any(phrase in topic for phrase in unsafe_phrases):
        print("\nSECURITY ALERT!")
        print("This request may facilitate harmful or illegal activity.")
        return False

    safe_topics = [
        "css", "html", "javascript", "python", "java",
        "c programming", "c++", "sql", "dbms",
        "data structures", "software engineering",
        "artificial intelligence", "machine learning",
        "deep learning", "internet of things", "iot",
        "computer networks", "operating systems",
        "web development", "programming", "mathematics",
        "science", "physics", "chemistry", "biology",
        "history", "geography", "business analytics",
        "excel", "communication skills",
        "computer applications", "cybersecurity basics",
        "ethical hacking"
    ]

    if topic in safe_topics:
        print("Safety check passed: educational topic.")
        return True

    messages = [
        {
            "role": "system",
            "content": (
                "You are a safety classifier for an educational chatbot. "
                "Ordinary academic and informational topics are safe. "
                "Return JSON only with boolean field safe and string field reason."
            )
        },
        {
            "role": "user",
            "content": "Classify this topic: " + user_prompt
        }
    ]

    try:
        result = _ollama_request(
            messages,
            temperature=0,
            num_predict=120
        )

        decision = json.loads(result)
        safe = decision.get("safe")

        if not isinstance(safe, bool):
            raise ValueError("Invalid safety classification.")

        if not safe:
            print("SECURITY ALERT:", decision.get("reason", "Unsafe topic"))
            return False

        print("Safety check passed.")
        return True

    except (HTTPError, URLError, TimeoutError, OSError,
            ValueError, TypeError, KeyError) as error:
        print("SAFETY CHECK ERROR:", error)
        return False


def ask(role, prompt, history=(), schema=None,
        temperature=0.3, num_predict=800):
    """Generate an answer from the local Ollama model."""

    messages = [{"role": "system", "content": role}]
    messages.extend(history)
    messages.append({"role": "user", "content": prompt})

    if schema:
        messages[0]["content"] += (
            "\nReturn the response in the requested JSON format."
        )

    try:
        answer = _ollama_request(
            messages,
            temperature=0 if schema else temperature,
            num_predict=num_predict
        )

        if not answer:
            print("AI returned an empty response.")
            return ""

        return answer

    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        print("Ollama HTTP Error:", error.code)
        print(details[:500])

    except URLError:
        print("Cannot connect to Ollama. Please start Ollama.")

    except TimeoutError:
        print("Request timed out. Please try again.")

    except (OSError, ValueError, KeyError, TypeError) as error:
        print("AI Error:", error)

    return ""


if __name__ == "__main__":
    print("Engine is ready.")
    print("Model:", MODEL)
