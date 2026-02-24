from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from config.config import ADMINS
from keyboards.inline.product_add import categories_kb, units_kb, CATEGORY_MAP, UNIT_MAP
from services.db_api.sql_lite import DB
from states.product_add import ProductAdd


router = Router()


def _is_admin(user_id: int) -> bool:
    return user_id in ADMINS


@router.message(F.text == "➕ Добавить продукт")
async def add_product_start(message: Message, state: FSMContext):
    if not _is_admin(message.from_user.id):
        return

    await state.clear()
    await state.set_state(ProductAdd.category)
    await message.answer("Шаг 1 — Категория:", reply_markup=categories_kb())


@router.callback_query(ProductAdd.category, F.data.startswith("prod_cat:"))
async def add_product_category(callback: CallbackQuery, state: FSMContext):
    if not _is_admin(callback.from_user.id):
        await callback.answer()
        return

    key = callback.data.split(":", 1)[1]
    title = CATEGORY_MAP.get(key)
    if not title:
        await callback.answer("Неизвестная категория")
        return

    await state.update_data(category=title)
    await state.set_state(ProductAdd.name)
    await callback.message.answer("Введите название продукта:")
    await callback.answer()


@router.message(ProductAdd.name)
async def add_product_name(message: Message, state: FSMContext):
    if not _is_admin(message.from_user.id):
        return

    name = (message.text or "").strip()
    if not name:
        await message.answer("Введите название продукта:")
        return

    await state.update_data(name=name)
    await state.set_state(ProductAdd.price)
    await message.answer("Введите цену:")


@router.message(ProductAdd.price)
async def add_product_price(message: Message, state: FSMContext):
    if not _is_admin(message.from_user.id):
        return

    raw = (message.text or "").replace(",", ".").strip()
    try:
        price = float(raw)
    except ValueError:
        await message.answer("Введите цену числом:")
        return

    if price <= 0:
        await message.answer("Цена должна быть больше 0. Введите цену:")
        return

    await state.update_data(price=price)
    await state.set_state(ProductAdd.unit)
    await message.answer("Шаг 4 — Единица измерения:", reply_markup=units_kb())


@router.callback_query(ProductAdd.unit, F.data.startswith("prod_unit:"))
async def add_product_unit(callback: CallbackQuery, state: FSMContext):
    if not _is_admin(callback.from_user.id):
        await callback.answer()
        return

    key = callback.data.split(":", 1)[1]
    unit_title = UNIT_MAP.get(key)
    if not unit_title:
        await callback.answer("Неизвестная единица")
        return

    data = await state.get_data()
    category = data.get("category")
    name = data.get("name")
    price = data.get("price")

    if not category or not name or price is None:
        await state.clear()
        await callback.message.answer("Состояние сброшено. Начните заново: ➕ Добавить продукт")
        await callback.answer()
        return

    await DB.add_product(category=category, name=name, price=float(price), unit=unit_title)
    await state.clear()

    await callback.message.answer("✅ Продукт успешно добавлен!")
    await callback.answer()
