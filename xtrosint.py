import nest_asyncio
nest_asyncio.apply()

import requests

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# 🔑 PUT YOUR BOT TOKEN HERE
BOT_TOKEN = "8544674092:AAFXWkeokyA0tL3u1QtUaiZyxh4X61Q0jyk"

# 🌐 API
API_URL = "https://num-free-rootx-jai-shree-ram-14-day.vercel.app/"
API_KEY = "lundkinger"

# 🔒 Protected numbers
PROTECTED = {
    "6299871935",
    "7541970950",
    "7541970951",
    "9931007689",
    "7277375301"
}

# User state
STATE = {}

# Menu buttons
def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📱 Phone Lookup", callback_data="phone")]
    ])

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔎 OSINT BOT READY\nClick button below",
        reply_markup=menu()
    )

# Button click
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    STATE[query.from_user.id] = query.data

    await query.message.reply_text("📱 Send phone number")

# Lookup function
def lookup(number):

    if number in PROTECTED:
        return "❌ This number is protected"

    try:
        params = {
            "key": API_KEY,
            "number": number
        }

        r = requests.get(API_URL, params=params, timeout=10)

        return r.text

    except Exception as e:
        return f"❌ Error: {e}"

# Message handler
async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.message.from_user.id

    if STATE.get(user_id) == "phone":

        number = update.message.text

        msg = await update.message.reply_text("⏳ Searching...")

        result = lookup(number)

        await msg.edit_text(result)

        STATE[user_id] = None

# Main
def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT, message))

    print("✅ BOT RUNNING")

    app.run_polling()

main()