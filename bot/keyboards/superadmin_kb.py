from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

superadmin_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="/create_user"),
            KeyboardButton(text="/all_users"),
        ],
        [
            KeyboardButton(text="/update_user"),
            KeyboardButton(text="/delete_user"),
        ],
        [
            KeyboardButton(text="/all_items"),
            KeyboardButton(text="/create_item"),
        ],
        [
            KeyboardButton(text="/update_item"),
            KeyboardButton(text="/delete_item"),
        ],
    ],
    resize_keyboard=True
)
