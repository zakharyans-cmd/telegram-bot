from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor

TOKEN = "ВСТАВЬ_СЮДА_ТОКЕН"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(KeyboardButton("📊 Как работает"))
keyboard.add(KeyboardButton("💰 Цена"))
keyboard.add(KeyboardButton("🚀 Хочу бота"))

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "Привет 👋\nЯ демонстрационный бизнес-бот",
        reply_markup=keyboard
    )

@dp.message_handler(lambda message: message.text == "📊 Как работает")
async def how(message: types.Message):
    await message.answer("Бот отвечает клиентам и собирает заявки 24/7")

@dp.message_handler(lambda message: message.text == "💰 Цена")
async def price(message: types.Message):
    await message.answer("Стоимость от 200€ до 400€")

@dp.message_handler(lambda message: message.text == "🚀 Хочу бота")
async def lead(message: types.Message):
    await message.answer("Напиши мне: чем ты занимаешься и что нужно автоматизировать")

if __name__ == "__main__":
    executor.start_polling(dp)
