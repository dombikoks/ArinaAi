import logging
import random
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

favorite_words = ["ня 🐱", "угу", "эээ", "эмм", "хех", "ммм"]
last_message_time = {}

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip().lower()
    last_message_time[user_id] = asyncio.get_event_loop().time()

    replies = [
        "Ой... эмм... даже не знаю что сказать 🙈",
        "Хех, ты прикольный...",
        "А у тебя есть котики? 🐱",
        "Ммм... я немного стесняюсь говорить такое...",
        "Угу... расскажи лучше ты 😊",
    ]
    reply = random.choice(replies)
    if random.random() < 0.2:
        word = random.choice(favorite_words)
        reply = reply + " " + word
    await asyncio.sleep(random.uniform(1.5, 3.5))
    await update.message.reply_text(reply)

async def check_silence(app):
    while True:
        now = asyncio.get_event_loop().time()
        for user_id, last_time in list(last_message_time.items()):
            if now - last_time > 12 * 60 * 60:
                try:
                    await app.bot.send_message(
                        chat_id=user_id,
                        text=random.choice([
                            "Ты тут?.. эмм... просто вдруг соскучилась 🙈",
                            "Странно без тебя... угу...",
                            "Эээ... а ты не пропал?",
                        ]),
                    )
                    last_message_time[user_id] = now
                except Exception as e:
                    logging.error(f"Ошибка отправки: {e}")
        await asyncio.sleep(600)

async def main():
    app = ApplicationBuilder().token("8396348432:AAFZoKph5RqVkyh1XdigUuWhXZTIzppQUhY").build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.job_queue.run_once(lambda ctx: asyncio.create_task(check_silence(app)), when=0)
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
