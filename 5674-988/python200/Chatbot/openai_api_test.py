import openai

completion = openai.chat.completions.create(
  model="gpt-4o-mini",
  messages=[    
    {"role": "user", "content": "파이썬 언어에 대해 간략하게 말해줘"}
  ]
)

print(completion.choices[0].message.content)