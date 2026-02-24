from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def products_list_kb(product_ids: list[int]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for pid in product_ids:
        builder.button(text=f"➕ В корзину #{pid}", callback_data=f"cart_add:{pid}")
    builder.adjust(1)
    return builder.as_markup()


def cart_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🗑 Очистить корзину", callback_data="cart_clear")
    builder.adjust(1)
    return builder.as_markup()
