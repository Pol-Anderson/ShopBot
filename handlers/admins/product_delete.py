from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from config.config import ADMINS
from keyboards.inline.admin_products import admin_products_delete_kb
from services.db_api.sql_lite import DB


router = Router()


def _is_admin(user_id: int) -> bool:
    return user_id in ADMINS


def _format_products(rows) -> str:
    if not rows:
        return "Пока нет продуктов."

    lines = []
    for product_id, category, name, price, unit in rows:
        lines.append(f"{product_id}. {category} — {name} — {price:g} / {unit}")
    return "\n".join(lines)


@router.message(F.text == "🗑 Удалить продукт")
async def delete_product_list(message: Message):
    if not _is_admin(message.from_user.id):
        return

    rows = await DB.get_products()
    if not rows:
        await message.answer(_format_products(rows))
        return

    product_ids = [row[0] for row in rows]
    await message.answer(_format_products(rows), reply_markup=admin_products_delete_kb(product_ids))


@router.callback_query(F.data.startswith("prod_del:"))
async def delete_product_confirm(callback: CallbackQuery):
    if not _is_admin(callback.from_user.id):
        await callback.answer()
        return

    try:
        product_id = int(callback.data.split(":", 1)[1])
    except ValueError:
        await callback.answer("Некорректный id")
        return

    await DB.delete_product(product_id=product_id)
    await callback.answer("Удалено")

    rows = await DB.get_products()
    if not rows:
        await callback.message.answer("Пока нет продуктов.")
        return

    product_ids = [row[0] for row in rows]
    await callback.message.answer(_format_products(rows), reply_markup=admin_products_delete_kb(product_ids))
