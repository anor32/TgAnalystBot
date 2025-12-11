import asyncio

from aiogram import Bot, Dispatcher, F
import os

from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

from backend.ai_model import AimlBots
from backend.database_controller import DBController

load_dotenv()
class BotAnalyst:

    def __init__(self):
        self.bot = Bot(os.getenv('BOT_TOKEN'))
        self.disp = Dispatcher()
        self.ai_model = AimlBots()
        self.db = DBController()
        self.__register_handlers()

    def __register_handlers(self):
        @self.disp.message(F.text)
        async def listen_request(message: Message):
            user_query = f"Запрос Пользователя {message.text}"

            with open('prompt.txt', 'r', encoding='utf-8') as f:
                prompt = f.read() + user_query


            sql_query = self.ai_model.generate_sql_query(prompt)
            if sql_query.lower() == 'ошибка':
                 await message.answer('Ошибка неправильный запрос')


    async def main(self):
        await self.disp.start_polling(self.bot)


if __name__ == '__main__':
    ba = BotAnalyst()

    asyncio.run(ba.main())