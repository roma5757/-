import os
import random
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup
from aiogram.filters import Command
from aiohttp import web

TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")  # https://your-app-name.up.railway.app

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Клавиатура
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton("🎲 Кубик (1-6)")],
        [KeyboardButton("🎯 Число 1-100")],
        [KeyboardButton("🪙 Монетка")],
        [KeyboardButton("🔢 Своё число")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("🎲 Добро пожаловать в Randomize Bot!\nВыбери вариант:", reply_markup=keyboard)

@dp.message(lambda message: message.text == "🎲 Кубик (1-6)")
async def dice(message: Message):
    await message.answer(f"🎲 Выпало число: {random.randint(1,6)}")

@dp.message(lambda message: message.text == "🎯 Число 1-100")
async def hundred(message: Message):
    await message.answer(f"🎯 Случайное число: {random.randint(1,100)}")

@dp.message(lambda message: message.text == "🪙 Монетка")
async def coin(message: Message):
    await message.answer(f"🪙 Результат: {random.choice(['Орёл 🦅', 'Решка 🪙'])}")

@dp.message(lambda message: message.text == "🔢 Своё число")
async def custom(message: Message):
    await message.answer("Напиши диапазон в формате: 10-50")

@dp.message()
async def custom_range(message: Message):
    if "-" in message.text:
        try:
            start, end = map(int, message.text.split("-"))
            await message.answer(f"🔢 Случайное число: {random.randint(start, end)}")
        except:
            await message.answer("❌ Неверный формат. Пример: 5-20")

# Webhook
async def handle(request):
    data = await request.json()
    update = types.Update(**data)
    await dp.process_update(update)
    return web.Response()

app = web.Application()
app.router.add_post(f"/{TOKEN}", handle)

async def on_startup(app):
    await bot.set_webhook(f"{WEBHOOK_URL}/{TOKEN}")

async def on_shutdown(app):
    await bot.delete_webhook()

app.on_startup.append(on_startup)
app.on_shutdown.append(on_shutdown)

if __name__ == "__main__":
    web.run_app(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))