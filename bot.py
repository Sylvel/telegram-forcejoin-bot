# bot.py
import logging
from telegram import Update, ChatJoinRequest
from telegram.ext import ApplicationBuilder, ChatJoinRequestHandler, ContextTypes
from telegram.request import HTTPXRequest
from config import TOKEN, NOT_JOINED_MSG, WELCOME_MSG, REQUIRED_CHANNELS
from db import add_user, user_exists
from utils import format_channels_links

logging.basicConfig(level=logging.INFO)

async def handle_join_request(update: Update, context: ContextTypes.DEFAULT_TYPE):
    req: ChatJoinRequest = update.chat_join_request
    user = req.from_user

    if user_exists(user.id):
        await context.bot.approve_chat_join_request(req.chat.id, user.id)
        return

    for channel_id in REQUIRED_CHANNELS:
        try:
            member = await context.bot.get_chat_member(channel_id, user.id)
            if member.status in ["left", "kicked"]:
                channels_links = format_channels_links()
                await context.bot.send_message(
                    chat_id=req.chat.id,
                    text=NOT_JOINED_MSG.format(user_name=user.first_name, channels=channels_links)
                )
                await context.bot.decline_chat_join_request(req.chat.id, user.id)
                return
        except Exception as e:
            logging.error(f"Erreur vérification : {e}")

    await context.bot.approve_chat_join_request(req.chat.id, user.id)
    add_user(user.id, user.username or user.first_name)
    await context.bot.send_message(
        chat_id=req.chat.id,
        text=WELCOME_MSG.format(user_name=user.first_name)
    )

# ✅ VERSION AVEC TIMEOUT AUGMENTÉ
if __name__ == "__main__":
    # Créer une requête avec timeout plus long
    request = HTTPXRequest(connection_pool_size=8, connect_timeout=30.0, read_timeout=30.0)
    
    app = ApplicationBuilder().token(TOKEN).request(request).build()
    app.add_handler(ChatJoinRequestHandler(handle_join_request))
    print("🤖 Bot démarré…")
    app.run_polling()