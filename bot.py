import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Вставьте сюда токен вашего бота от BotFather
BOT_TOKEN = "8351502438:AAE6wu5O9t21RQZCQJ1hsLQFMEkvPOKmWD0"

# Ваш Telegram ID (узнаете через @userinfobot)
YOUR_TELEGRAM_ID = 522617954  # Замените на ваш реальный ID

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Приветствие при команде /start
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! 👋\n\n"
        "Здесь ты можешь задать мне вопрос абсолютно анонимно.\n"
        "Просто напиши его в этот чат.\n\n"
        "Я отвечу на интересные вопросы в своём канале."
    )


# Обработка всех остальных сообщений
@dp.message()
async def question_handler(message: types.Message):
    # Пересылаем вопрос вам
    await bot.send_message(
        chat_id=YOUR_TELEGRAM_ID,
        text=f"📩 Новый анонимный вопрос:\n\n{message.text}"
    )
    
    # Подтверждаем пользователю, что вопрос отправлен
    await message.answer(
        "Спасибо за вопрос! ✅\n"
        "✅\nОтвечу в канале."
    )


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())