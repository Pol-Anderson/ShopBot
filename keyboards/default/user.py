from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def user_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📦 Продукты")],
            [KeyboardButton(text="🛒 Корзина")],
        ],
        resize_keyboard=True,
    )
