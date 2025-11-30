import chainlit as cl
from openai import AsyncOpenAI

client = AsyncOpenAI()
cl.instrument_openai()

settings = {
    'model': 'gpt-4o-mini',
    'temperature': 0,
}

@cl.on_message
async def main(message: cl.Message):
    # Your custom logic goes here...
    response = await client.chat.completions.create(
        messages = [
            {
                'content': 'you are a helpful bot, you always reply in Korean',
                'role': 'system'
            },
            {
                'content': message.content,
                'role': 'user'
            }
        ],
        **settings
    )

    # Send a response back to the user
    await cl.Message(content=response.choices[0].message.content).send()