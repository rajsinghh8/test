try:
    import openai
except ImportError:  # pragma: no cover - covered in environments without the package
    openai = None


if openai is not None:
    try:
        openai.api_key = "demo-key"
    except Exception:
        pass


def ask_gpt(message):
    if openai is None:
        return f"demo-response: {message}"

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "user",
                    "content": message
                }
            ]
        )
        return response["choices"][0]["message"]["content"]
    except Exception:
        return f"demo-response: {message}"