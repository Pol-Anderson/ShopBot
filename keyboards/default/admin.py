from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def admin_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Добавить продукт")],
            [KeyboardButton(text="🗑 Удалить продукт")],
            [KeyboardButton(text="📦 Продукты")],
            [KeyboardButton(text="🛒 Корзина")],
        ],
        resize_keyboard=True,
    )
