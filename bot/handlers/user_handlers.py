from aiogram import Router, F
from aiogram.types import Message
from bot.api_requests import get_items, get_item, create_order

router = Router()

@router.message(F.commands(["all_items"]))
async def all_items_handler(message: Message):
    items = get_items()
    await message.answer(f"Список товаров:\n{items}")

@router.message(F.commands(["item_info"]))
async def item_info_handler(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Использование: /item_info <id>")
        return
    item_id = args[1]
    item = get_item(item_id)
    if not item:
        await message.answer("Такого товара нет.")
        return
    await message.answer(f"Информация о товаре:\n{item}")

@router.message(F.commands(["buy"]))
async def buy_item_handler(message: Message):
    args = message.text.split()
    if len(args) < 3:
        await message.answer("Использование: /buy <id> <количество>")
        return
    item_id = args[1]
    try:
        quantity = int(args[2])
    except ValueError:
        await message.answer("Количество должно быть числом.")
        return
    try:
        order = create_order({
            "item_id": item_id,
            "quantity": quantity,
            "user_id": message.from_user.id
        })
        await message.answer(f"Заказ оформлен:\n{order}")
    except Exception:
        await message.answer("Произошла ошибка при оформлении заказа.")
