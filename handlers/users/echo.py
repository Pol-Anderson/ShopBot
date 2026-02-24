from aiogram import Router
from aiogram.types import Message
from services.db_api.sql_lite import DB
router = Router()

@router.message()
async def bot_echo(message: Message):
    await DB.execute(
        sql="INSERT OR IGNORE INTO users_chat values (?, ?)",
        parameters=(message .from_user.id, message.text),
        commit=True
    )
    await message.answer(message.text)
