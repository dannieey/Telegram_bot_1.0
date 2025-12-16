from aiogram.fsm.state import State, StatesGroup

class CreateItem(StatesGroup):
    waiting_for_name = State()
    waiting_for_price = State()
    waiting_for_category = State()

class UpdateItem(StatesGroup):
    waiting_for_id = State()
    waiting_for_name = State()
    waiting_for_price = State()
    waiting_for_category = State()
