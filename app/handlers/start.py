from telegram import Update
from telegram.ext import ContextTypes


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = (
        "👋 Hello! I am the Manual Tag Bot.\n\n"
        "Commands:\n"
        "/add @username\n"
        "/remove @username\n"
        "/list\n"
        "/all"
    )

    await update.message.reply_text(text)