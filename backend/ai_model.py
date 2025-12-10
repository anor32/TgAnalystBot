import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
class AimlBots:
    model = "kwaipilot/kat-coder-pro:free"
    def generate_sql_query(self,prompt:str) -> str:
        """отправляет запрос нейросети принимает пользовательский промпт возвращает ответ от бота"""
        api_key = os.getenv('OPENAI_API_KEY')
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )


        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt

                },
            ],
         )
        ai_response = response.choices[0].message.content
        return ai_response


