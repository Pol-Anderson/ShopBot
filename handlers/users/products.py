from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

from keyboards.inline.products import products_list_kb
from services.db_api.sql_lite import DB


router = Router()


def _format_products(rows) -> str:
    if not rows:
        return "Пока нет продуктов."

    lines = []
    for product_id, category, name, price, unit in rows:
        lines.append(f"{product_id}. {category} — {name} — {price:g} / {unit}")
    return "\n".join(lines)


@router.message(Command("products"))
async def products_cmd(message: Message):
    rows = await DB.get_products()
    if not rows:
        await message.answer(_format_products(rows))
        return

    product_ids = [row[0] for row in rows]
    await message.answer(_format_products(rows), reply_markup=products_list_kb(product_ids))


@router.message(F.text == "📦 Продукты")
async def products_btn(message: Message):
    rows = await DB.get_products()
    if not rows:
        await message.answer(_format_products(rows))
        return

    product_ids = [row[0] for row in rows]
    await message.answer(_format_products(rows), reply_markup=products_list_kb(product_ids))
