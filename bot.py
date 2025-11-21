import os
import requests
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)


def ask_ai(text):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}"}
    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Қазақ тілінде медициналық ақпараттық кеңес бер."},
            {"role": "user", "content": text},
        ]
    }

    r = requests.post(url, json=data, headers=headers)
    return r.json()["choices"][0]["message"]["content"]


@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer("Сәлем! Мед-бот қосылды. Не мазалайды?")


@dp.message_handler()
async def answer_med(message: types.Message):
    text = message.text
    answer = ask_ai(text)
    await message.answer(answer)


executor.start_polling(dp)
