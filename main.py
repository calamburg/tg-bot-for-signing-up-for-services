import asyncio

from keyboards import admin_kb

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from handlers import ADMIN_ID
from handlers import router

from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN: str = os.getenv("TOKEN")
if not BOT_TOKEN:
    raise ValueError("TOKEN not found in .env")

async def main():
    bot = Bot(token=BOT_TOKEN)

    dp = Dispatcher()
    dp.include_router(router)

    dp.startup.register(on_startup)

    await dp.start_polling(bot)

async def on_startup(bot: Bot):
    await bot.send_message(ADMIN_ID,"Admin panel",
                           reply_markup=admin_kb)




if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot on technical robots")

