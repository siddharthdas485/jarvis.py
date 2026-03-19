from openai import OpenAI

client = OpenAI(
    api_key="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",
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "you are a virtual assistant named jarvis skilled in general tasks like alexa and google cloud"},
        {"role": "user", "content": "what is coding"}
    ]
)

print(completion.choices[0].message.content)
