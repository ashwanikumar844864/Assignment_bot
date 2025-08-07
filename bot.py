from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8260487836:AAGFhhYTZjlO1tt-KRP2--_VTUDNjXsRngs"

assignments = {
    "4.1": "https://drive.google.com/file/d/1uMjuGH7VJZUKUz7DhkCrQnGV8OqMZgWM/view?usp=drivesdk",
    "6.1": "https://drive.google.com/file/d/1uZoijcJ0qkYrNBHVMaAbwlAdOZnE0f5X/view?usp=drivesdk",
    "7.1": "https://drive.google.com/file/d/1uaeQoZ4zWrHz2Riy-EXyi-HMczHeWZs4/view?usp=drivesdk",
}

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat.type != "group":
        return

    text = update.message.text.lower()

    for key in assignments:
        if key in text:
            await update.message.reply_text(assignments[key])
            return

    if "assignment" in text or "help" in text:
        await update.message.reply_text("Maaf kijiye, is assignment ka solution available nahi hai.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()
