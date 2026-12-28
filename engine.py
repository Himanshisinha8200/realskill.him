import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError


MODEL = os.getenv("reakskill.him", "qwen2.5:1.5b")

URL = "http://127.0.0.1:11434/api/chat"


def ask(role, prompt, history=(), schema=None):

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
            "num_ctx": 2048,
            "num_predict": 384,
            "temperature": 0 if schema else 0.3
        }
    }

    if schema:
        data["format"] = schema

    req = Request(
        URL,
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"}
    )

    print("Thinking...")

    try:
        with urlopen(req, timeout=180) as response:
            result = json.load(response)

        answer = result["message"]["content"].strip()

        if not answer or result.get("done_reason") == "length":
            raise ValueError()

        return answer

    except HTTPError as err:
        print("Ollama error", err.code, "- check ollama list and RAM.")

    except OSError:
        print("Open Ollama or retry with a smaller model.")

    except (ValueError, KeyError, TypeError, AttributeError):
        print("Incomplete reply. Try a shorter request.")

    return ""


if __name__ == "__main__":
    print(ask("Be brief.", "Say hello to the class."))