import openai

openai.api_key = "demo-key"


def ask_gpt(message):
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