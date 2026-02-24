from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from config.config import ADMINS
from keyboards.default.admin import admin_main_menu
from keyboards.default.user import user_main_menu
from services.db_api.sql_lite import DB
router = Router()

@router.message(CommandStart())
async def bot_start(message: Message):
    await DB.execute(
        sql="INSERT OR IGNORE INTO users values (?, ?, ?, ?, NULL, NULL)",
        parameters=(message.from_user.id, message.from_user.first_name, message.from_user.last_name, message.from_user.username),
        commit=True
    )
    if message.from_user.id in ADMINS:
        await message.answer("Salom 👋", reply_markup=admin_main_menu())
        return

    await message.answer("Salom 👋", reply_markup=user_main_menu())
