from aiogram.fsm.state import StatesGroup, State


class ProductAdd(StatesGroup):
    category = State()
    name = State()
    price = State()
    unit = State()
