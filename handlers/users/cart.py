from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command

from keyboards.inline.products import products_list_kb, cart_kb
from services.db_api.sql_lite import DB


router = Router()


def _format_cart(rows) -> str:
    if not rows:
        return "Корзина пуста."

    total = 0.0
    lines = []
    for product_id, category, name, price, unit, qty in rows:
        subtotal = float(price) * int(qty)
        total += subtotal
        lines.append(f"{product_id}. {category} — {name} — {price:g} / {unit} x {qty} = {subtotal:g}")

    lines.append(f"\nИтого: {total:g}")
    return "\n".join(lines)


@router.message(Command("cart"))
async def cart_cmd(message: Message):
    rows = await DB.get_cart(user_id=message.from_user.id)
    await message.answer(_format_cart(rows), reply_markup=cart_kb())


@router.message(F.text == "🛒 Корзина")
async def cart_btn(message: Message):
    rows = await DB.get_cart(user_id=message.from_user.id)
    await message.answer(_format_cart(rows), reply_markup=cart_kb())


@router.callback_query(F.data.startswith("cart_add:"))
async def cart_add(callback: CallbackQuery):
    try:
        product_id = int(callback.data.split(":", 1)[1])
    except ValueError:
        await callback.answer("Некорректный товар")
        return

    await DB.add_to_cart(user_id=callback.from_user.id, product_id=product_id, quantity=1)
    await callback.answer("Добавлено в корзину")


@router.callback_query(F.data == "cart_clear")
async def cart_clear(callback: CallbackQuery):
    await DB.clear_cart(user_id=callback.from_user.id)
    await callback.message.answer("Корзина очищена")
    await callback.answer()
