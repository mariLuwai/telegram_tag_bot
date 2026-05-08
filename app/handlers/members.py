from telegram import Update
from telegram.ext import ContextTypes

from app.services.member_service import MemberService

service = MemberService()


async def add_user(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "❌ Usage: /add @username"
        )
        return

    username = context.args[0]

    success = service.add_member(username)

    if success:
        await update.message.reply_text(
            f"✅ Added {username}"
        )
    else:
        await update.message.reply_text(
            f"⚠️ {username} already exists"
        )


async def remove_user(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "❌ Usage: /remove @username"
        )
        return

    username = context.args[0]

    success = service.remove_member(username)

    if success:
        await update.message.reply_text(
            f"🗑️ Removed {username}"
        )
    else:
        await update.message.reply_text(
            f"⚠️ {username} not found"
        )


async def list_users(update: Update, context: ContextTypes.DEFAULT_TYPE):

    members = service.get_members()

    if not members:
        await update.message.reply_text("📭 Empty list")
        return

    text = "📋 Members:\n\n"
    text += "\n".join(members)

    await update.message.reply_text(text)