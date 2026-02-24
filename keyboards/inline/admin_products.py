from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def admin_products_delete_kb(product_ids: list[int]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for pid in product_ids:
        builder.button(text=f"🗑 Удалить #{pid}", callback_data=f"prod_del:{pid}")
    builder.adjust(1)
    return builder.as_markup()
