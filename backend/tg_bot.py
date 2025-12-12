import asyncio

from aiogram import Bot, Dispatcher, F


from aiogram.filters import CommandStart
from aiogram.types import Message


from backend.ai_model import AimlBots
from backend.config import BOT_TOKEN
from backend.database_controller import DBController
class BotAnalyst:


    def __init__(self):
        self.bot = Bot(BOT_TOKEN)
        self.disp = Dispatcher()
        self.ai_model = AimlBots()
        self.db = DBController()
        self.__register_handlers()

    def __register_handlers(self):
        @self.disp.message(CommandStart())
        async def listen_request(message: Message):
            await message.answer('Бот готов к использованию пишите запрос касательно таблиц')
        @self.disp.message(F.text)
        async def listen_request(message: Message):
            user_query = f"!Запрос Пользователя {message.text}!"
            with open('../prompt.txt', 'r', encoding='utf-8') as f:
                prompt = f.read() + user_query
            sql_query = self.ai_model.generate_sql_query(prompt)
            if sql_query.lower() == 'ошибка':
                 await message.answer('Ошибка неправильный запрос')
            else:
                print(sql_query)
                try:
                    result = str(DBController.send_raw_sql_query(sql_query))

                    await message.answer(result)
                except Exception as e:
                    print(e,"ошибка неверный запрос ")

    async def main(self):
        print('Бот успешно запущен')
        await self.disp.start_polling(self.bot)


if __name__ == '__main__':
    ba = BotAnalyst()

    asyncio.run(ba.main())