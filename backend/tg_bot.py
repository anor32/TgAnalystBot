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
        # self.__register_handlers()

    def __register_handlers(self):
        @self.disp.message(F.text)
        async def listen_request(message: Message):
            user_query = message.text
            prompt = f"""Ты — SQL-генератор. На основе запроса на русском языке генерируй только корректный SELECT-запрос для базы данных видео. Если не можешь, верни "Ошибка".
            Парси даты: "28 ноября 2025" → '2025-11-28'.
            Схема БД:
            videos: id, creator_id, video_created_at, views_count, likes_count, comments_count, reports_count, created_at, updated_at.
            video_snapshots: id, video_id, views_count, likes_count, comments_count, reports_count, delta_views_count, delta_likes_count, delta_comments_count, delta_reports_count, created_at, updated_at.
            Запрос: {user_query}"""

            sql_query = self.ai_model.generate_sql_query(prompt)
            if sql_query.lower() == 'ошибка':
                 await message.answer('Ошибка неправильный запрос')


    async def main(self):
        await self.disp.start_polling(self.bot)


if __name__ == '__main__':
    ba = BotAnalyst()

    asyncio.run(ba.main())