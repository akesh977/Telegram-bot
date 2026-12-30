import asyncio
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "9054045742:AAHLBn62QZhjK-cIOsWM84iXTrjipuRmTYo")
MEGA_LINK = "https://mega.nz/folder/bPR1QCTR#wzKdiD49MZizZl9wFTzKig"
DELETE_AFTER_SECONDS = 300


async def delete_message_later(context: ContextTypes.DEFAULT_TYPE) -> None:
    job_data = context.job.data
    chat_id = job_data["chat_id"]
    message_id = job_data["message_id"]

    try:
        await context.bot.delete_message(chat_id=chat_id, message_id=message_id)
    except Exception:
        pass


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return

    args = context.args

    if args and args[0] == "sophiedee":
        await update.message.reply_text(
            "இதோ உங்களுக்கான Sophie D லிங்க்!\n"
            "லிங்க்: https://example.com/sophiedee-link"
        )
        return

    payload_note = f" (ID: {args[0]})" if args else ""

    sent_msg = await update.message.reply_text(
        f"Your file is ready{payload_note}.\n"
        f"Link: {MEGA_LINK}\n\n"
        f"This message will be deleted in 5 minutes."
    )

    if context.job_queue:
        context.job_queue.run_once(
            delete_message_later,
            when=DELETE_AFTER_SECONDS,
            data={"chat_id": sent_msg.chat_id, "message_id": sent_msg.message_id},
        )
    else:
        asyncio.create_task(
            _fallback_delete(context.bot, sent_msg.chat_id, sent_msg.message_id)
        )


async def _fallback_delete(bot, chat_id: int, message_id: int) -> None:
    await asyncio.sleep(DELETE_AFTER_SECONDS)
    try:
        await bot.delete_message(chat_id=chat_id, message_id=message_id)
    except Exception:
        pass


if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
  
