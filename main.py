import os
import logging
import asyncio

from aiogram import Bot, Dispatcher,Router
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message
from aiogram.fsm.storage.memory import MemoryStorage
from handlers.user import user
#from handlers.admin import admin
from dotenv import load_dotenv

load_dotenv()   

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)


async def main():
    bot=Bot(os.getenv('TOKEN'),default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp=Dispatcher()

    storage=MemoryStorage()

    dp.include_router(user)
    #dp.include_router(admin)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        logging.info('Bot started!')
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info('Bot stopped!')
        
   



