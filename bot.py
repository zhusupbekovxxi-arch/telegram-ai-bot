import requests
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TELEGRAM_TOKEN = "8410412631:AAHFP5iIrauttL2rGaht4wovumqI3aAFB6Q"
OPENAI_API_KEY = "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"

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
    user_text = message.text
    answer = ask_ai(user_text)
    await message.answer(answer)


executor.start_polling(dp, skip_updates=True)
