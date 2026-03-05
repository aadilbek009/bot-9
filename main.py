import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
import os
from dotenv import load_dotenv
load_dotenv()

bot5 = os.getenv('TOKEN')
bot = Bot(token=bot5)
dp = Dispatcher()

@dp.message(CommandStart())
async def g(a:Message):
    await a.answer('salamalikum')
async def main():
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())