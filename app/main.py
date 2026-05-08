from telegram.ext import (
    ApplicationBuilder,
    CommandHandler
)

from app.config.settings import BOT_TOKEN

from app.handlers.start import start
from app.handlers.members import (
    add_user,
    remove_user,
    list_users
)
from app.handlers.tag import tag_all


def main():

    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add_user))
    app.add_handler(CommandHandler("remove", remove_user))
    app.add_handler(CommandHandler("list", list_users))
    app.add_handler(CommandHandler("all", tag_all))

    print("✅ Bot running...")

    app.run_polling()


if __name__ == "__main__":
    main()