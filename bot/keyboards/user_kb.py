from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

user_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="/all_items"),
            KeyboardButton(text="/item_info"),
        ],
        [
            KeyboardButton(text="/buy"),
            KeyboardButton(text="/my_orders"),
        ],
    ],
    resize_keyboard=True
)
