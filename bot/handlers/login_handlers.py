from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from bot.states.login import LoginState  # твой FSM
from bot.keyboards.superadmin_kb import superadmin_kb
from bot.keyboards.admin_kb import admin_kb
from bot.keyboards.user_kb import user_kb
import requests

API_URL = "http://127.0.0.1:8000/api"

router = Router()

# ====== Старт логина ======
@router.message(Command("start"))
@router.message(Command("login"))
async def start_login(message: Message, state: FSMContext):
    await state.set_state(LoginState.waiting_for_username)
    await message.answer("Введите ваш username:")


@router.message(LoginState.waiting_for_username)
async def process_username(message: Message, state: FSMContext):
    await state.update_data(username=message.text)
    await state.set_state(LoginState.waiting_for_password)
    await message.answer("Введите ваш пароль:")


@router.message(LoginState.waiting_for_password)
async def process_password(message: Message, state: FSMContext):
    data = await state.get_data()
    username = data.get("username")
    password = message.text

    try:
        response = requests.post(f"{API_URL}/auth/login/", json={
            "username": username,
            "password": password
        })

        if response.status_code == 200:
            user_data = response.json()
            role = user_data.get("role")

            # Показываем клавиатуру в зависимости от роли
            if role == "superadmin":
                await message.answer("Вход успешен! Вы Superadmin.", reply_markup=superadmin_kb)
            elif role == "admin":
                await message.answer("Вход успешен! Вы Admin.", reply_markup=admin_kb)
            elif role == "user":
                await message.answer("Вход успешен! Вы User.", reply_markup=user_kb)
            else:
                await message.answer("Роль не определена.")
        else:
            await message.answer("Неверный логин или пароль. Попробуйте снова.")
            await state.clear()
    except Exception as e:
        await message.answer(f"Ошибка при подключении к API: {e}")
        await state.clear()
