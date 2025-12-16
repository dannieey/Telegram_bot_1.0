from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from bot.api_requests import get_items, get_item, create_item, update_item, delete_item
from bot.states.item import CreateItem, UpdateItem

router = Router()

@router.message(F.commands(["all_items"]))
async def all_items_handler(message: Message):
    items = get_items()
    await message.answer(f"Все товары:\n{items}")

@router.message(F.commands(["item_info"]))
async def item_info_handler(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Используй: /item_info <id>")
        return
    item_id = args[1]
    item = get_item(item_id)
    if not item:
        await message.answer("Товар не найден.")
        return
    await message.answer(f"Информация о товаре:\n{item}")

@router.message(F.commands(["delete_item"]))
async def delete_item_handler(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Используй: /delete_item <id>")
        return
    item_id = args[1]
    status = delete_item(item_id)
    if status in (200, 204):
        await message.answer("Товар успешно удалён.")
    else:
        await message.answer(f"Ошибка удаления. Код: {status}")

# ====== FSM CREATE ITEM ======
@router.message(F.commands(["create_item"]))
async def create_item_start(message: Message, state: FSMContext):
    await state.set_state(CreateItem.waiting_for_name)
    await message.answer("Введите название товара:")

@router.message(CreateItem.waiting_for_name)
async def create_item_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(CreateItem.waiting_for_price)
    await message.answer("Введите цену:")

@router.message(CreateItem.waiting_for_price)
async def create_item_price(message: Message, state: FSMContext):
    try:
        price = float(message.text)
    except ValueError:
        await message.answer("Цена должна быть числом!")
        return
    await state.update_data(price=price)
    await state.set_state(CreateItem.waiting_for_category)
    await message.answer("Введите категорию:")

@router.message(CreateItem.waiting_for_category)
async def create_item_category(message: Message, state: FSMContext):
    await state.update_data(category=message.text)
    data = await state.get_data()
    response = create_item({
        "name": data["name"],
        "price": data["price"],
        "category": data["category"]
    })
    await message.answer(f"Товар успешно создан:\n{response}")
    await state.clear()
