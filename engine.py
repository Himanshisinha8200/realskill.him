import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


MODEL = os.getenv("NOVA_MODEL", "qwen2.5:0.5b")
URL = "http://127.0.0.1:11434/api/chat"


def ask(
    role,
    prompt,
    history=(),
    schema=None,
    temperature=0.3,
    num_predict=800
):
    messages = [{"role": "system", "content": role}]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": prompt
    })

    data = {
        "model": MODEL,
        "stream": False,
        "messages": messages,
        "options": {
            "num_ctx": 4096,
            "num_predict": num_predict,
            "temperature": 0 if schema else temperature
        }
    }

    if schema:
        data["format"] = schema

    req = Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    print("\nThinking...")

    try:
        with urlopen(req, timeout=180) as response:
            result = json.load(response)

        answer = result.get("message", {}).get(
            "content", ""
        ).strip()

        if not answer:
            print("AI returned an empty response.")
            return ""

        if result.get("done_reason") == "length":
            print("Response reached token limit. Try a shorter topic.")

        return answer

    except HTTPError as err:
        details = err.read().decode("utf-8", errors="replace")
        print("Ollama HTTP Error:", err.code)
        print(details[:500])

    except URLError:
        print("Cannot connect to Ollama. Please start Ollama.")

    except TimeoutError:
        print("Request timed out. Please try again.")

    except (OSError, ValueError, KeyError, TypeError) as err:
        print("AI Error:", err)

    return ""


if __name__ == "__main__":
    print(ask(
        "You are a helpful AI teacher.",
        "Explain Python in 50 words."
    ))