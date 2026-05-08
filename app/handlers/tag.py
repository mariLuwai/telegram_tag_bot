from telegram import Update
from telegram.ext import ContextTypes

from app.services.member_service import MemberService
from app.utils.chunk import chunk_list
from app.config.settings import USERS_PER_MESSAGE

service = MemberService()


async def tag_all(update: Update, context: ContextTypes.DEFAULT_TYPE):

    members = service.get_members()

    if not members:
        await update.message.reply_text(
            "📭 No members registered"
        )
        return

    await update.message.reply_text(
        f"📣 Calling {len(members)} members..."
    )

    for chunk in chunk_list(members, USERS_PER_MESSAGE):

        msg = " ".join(chunk)

        await update.message.reply_text(msg)