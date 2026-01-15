# app/agent/base.py

import os
from abc import ABC
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class BaseAgent(ABC):
    def __init__(self, model: str = "llama3-70b-8192"):
        self.model = model
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def run(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
        )
        return response.choices[0].message.content
