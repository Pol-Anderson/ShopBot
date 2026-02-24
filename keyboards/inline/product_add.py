from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


CATEGORY_MAP = {
    "water": "💧 Вода",
    "food": "🍎 Еда",
    "drinks": "🥤 Напитки",
    "other": "📦 Другое",
}

UNIT_MAP = {
    "kg": "⚖ Кг",
    "liter": "🧴 Литр",
    "piece": "📦 Штука",
}


def categories_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, title in CATEGORY_MAP.items():
        builder.button(text=title, callback_data=f"prod_cat:{key}")
    builder.adjust(2)
    return builder.as_markup()


def units_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, title in UNIT_MAP.items():
        builder.button(text=title, callback_data=f"prod_unit:{key}")
    builder.adjust(2)
    return builder.as_markup()
