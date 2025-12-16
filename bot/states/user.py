from aiogram.fsm.state import State, StatesGroup

class CreateUser(StatesGroup):
    waiting_for_username = State()
    waiting_for_password = State()
    waiting_for_role = State()

class UpdateUser(StatesGroup):
    waiting_for_id = State()
    waiting_for_username = State()
    waiting_for_password = State()
    waiting_for_role = State()
