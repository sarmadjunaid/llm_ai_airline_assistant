from openai import OpenAI
from constants import MODEL
from config import initialize_configs

initialize_configs()


class Agent:

    def __init__(self, system_message):
        self.system_message = system_message
        self.openai = OpenAI()

    def chat(self, message, history):
        messages = [{"role": "system", "content": self.system_message}] + history + [{"role": "user", "content": message}]

        stream = self.openai.chat.completions.create(
            model=MODEL,
            messages=messages,
            stream=True
        )

        response = ''
        for chunk in stream:
            response += chunk.choices[0].delta.content or ''
            yield response
