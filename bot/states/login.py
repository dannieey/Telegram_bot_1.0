from aiogram.fsm.state import State, StatesGroup


class LoginState(StatesGroup):
    waiting_for_username = State()
    waiting_for_password = State()
#здесь получается пользовательно вводит значала свой юзернейм потом пароль
#после проверки через api назначается роль (админ/юзер/супер-админ) и открываются доступные команды
