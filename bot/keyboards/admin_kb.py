from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

admin_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="/all_users"),
            KeyboardButton(text="/user_info"),
        ],
    ],
    resize_keyboard=True
)
