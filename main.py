import logging
import os
from flask import Flask
from threading import Thread
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
import google.generativeai as genai

# Настройки
TELEGRAM_TOKEN = "ТВОЙ_ТОКЕН_TELEGRAM"
GEMINI_API_KEY = "AQ.Ab8RN6L7W6GORxZGfWMfx8yHPwOvpA3tmBSPNY4Sszxm0M5vnQ"

# Настройка ИИ
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Привет! Я бот на базе Gemini. Напиши мне что-нибудь.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response = model.generate_content(user_text)
    await context.bot.send_message(chat_id=update.effective_chat.id, text=response.text)

# Веб-сервер для поддержания активности (нужен для Render)
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

if __name__ == '__main__':
    Thread(target=run).start()
    application = ApplicationBuilder().token(8869584264:AAG6_v_ooPZx3tKUCDWXKtkq7k47gJbAUHs).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    application.run_polling()

