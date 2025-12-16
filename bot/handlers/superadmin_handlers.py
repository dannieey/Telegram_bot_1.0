from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from bot.api_requests import get_users, get_user, create_user, update_user, delete_user
from bot.states.user import CreateUser, UpdateUser

router = Router()

@router.message(F.commands(["all_users"]))
async def all_users_handler(message: Message):
    users = get_users()
    await message.answer(f"Все пользователи:\n{users}")

@router.message(F.commands(["user_info"]))
async def user_info_handler(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Используй: /user_info <id>")
        return
    user_id = args[1]
    user = get_user(user_id)
    if not user:
        await message.answer("Пользователь не найден.")
        return
    await message.answer(f"Информация о пользователе:\n{user}")

@router.message(F.commands(["delete_user"]))
async def delete_user_handler(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Используй: /delete_user <id>")
        return
    user_id = args[1]
    status = delete_user(user_id)
    if status in (200, 204):
        await message.answer("Пользователь успешно удалён.")
    else:
        await message.answer(f"Ошибка удаления. Код: {status}")

# ====== FSM CREATE USER ======
@router.message(F.commands(["create_user"]))
async def create_user_start(message: Message, state: FSMContext):
    await state.set_state(CreateUser.waiting_for_username)
    await message.answer("Введите username нового пользователя:")

@router.message(CreateUser.waiting_for_username)
async def create_user_username(message: Message, state: FSMContext):
    await state.update_data(username=message.text)
    await state.set_state(CreateUser.waiting_for_password)
    await message.answer("Введите пароль нового пользователя:")

@router.message(CreateUser.waiting_for_password)
async def create_user_password(message: Message, state: FSMContext):
    await state.update_data(password=message.text)
    await state.set_state(CreateUser.waiting_for_role)
    await message.answer("Введите роль (superadmin/admin/user):")

@router.message(CreateUser.waiting_for_role)
async def create_user_role(message: Message, state: FSMContext):
    role = message.text.lower()
    if role not in ["superadmin", "admin", "user"]:
        await message.answer("Роль должна быть: superadmin / admin / user")
        return
    data = await state.get_data()
    response = create_user({
        "username": data["username"],
        "password": data["password"],
        "role": role
    })
    await message.answer(f"Пользователь создан:\n{response}")
    await state.clear()

# ====== FSM UPDATE USER ======
@router.message(F.commands(["update_user"]))
async def update_user_start(message: Message, state: FSMContext):
    await state.set_state(UpdateUser.waiting_for_id)
    await message.answer("Введите ID пользователя для обновления:")

@router.message(UpdateUser.waiting_for_id)
async def update_user_id(message: Message, state: FSMContext):
    await state.update_data(user_id=message.text)
    await state.set_state(UpdateUser.waiting_for_username)
    await message.answer("Введите новый username:")

@router.message(UpdateUser.waiting_for_username)
async def update_user_username(message: Message, state: FSMContext):
    await state.update_data(username=message.text)
    await state.set_state(UpdateUser.waiting_for_password)
    await message.answer("Введите новый пароль:")

@router.message(UpdateUser.waiting_for_password)
async def update_user_password(message: Message, state: FSMContext):
    await state.update_data(password=message.text)
    await state.set_state(UpdateUser.waiting_for_role)
    await message.answer("Введите новую роль пользователя (superadmin/admin/user):")

@router.message(UpdateUser.waiting_for_role)
async def update_user_role(message: Message, state: FSMContext):
    role = message.text.lower()
    if role not in ["superadmin", "admin", "user"]:
        await message.answer("Некорректная роль! Только: superadmin / admin / user")
        return
    data = await state.get_data()
    response = update_user(data["user_id"], {
        "username": data["username"],
        "password": data["password"],
        "role": role
    })
    await message.answer(f"Пользователь обновлён:\n{response}")
    await state.clear()
