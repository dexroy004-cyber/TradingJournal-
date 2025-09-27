import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# ----------------- تنظیمات -----------------
TOKEN = "8384497158:AAFVni5iQtxvorq40fb8OvEt5h-rdJ72iSQ"   # توکن ربات

# ----------------- لاگ -----------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# ----------------- شروع ترید -----------------
async def start_trade(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("BTCUSDT", callback_data="symbol_BTCUSDT"),
         InlineKeyboardButton("EURUSD", callback_data="symbol_EURUSD")],
        [InlineKeyboardButton("خرید", callback_data="side_Buy"),
         InlineKeyboardButton("فروش", callback_data="side_Sell")],
        [InlineKeyboardButton("M15", callback_data="tf_M15"),
         InlineKeyboardButton("H1", callback_data="tf_H1"),
         InlineKeyboardButton("H4", callback_data="tf_H4")],
        [InlineKeyboardButton("✅ ثبت معامله", callback_data="finish")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("📓 لطفا اطلاعات معامله رو انتخاب کن:", reply_markup=reply_markup)

# ----------------- هندل دکمه‌ها -----------------
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data.split("_")

    if "trade_data" not in context.user_data:
        context.user_data["trade_data"] = {
            "symbol": "—",
            "side": "—",
            "tf": "—",
        }

    if data[0] == "symbol":
        context.user_data["trade_data"]["symbol"] = data[1]
    elif data[0] == "side":
        context.user_data["trade_data"]["side"] = data[1]
    elif data[0] == "tf":
        context.user_data["trade_data"]["tf"] = data[1]
    elif data[0] == "finish":
        trade = context.user_data["trade_data"]
        text = f"""
📓 ژورنال ترید

🔹 نماد: {trade['symbol']}
🔹 تایم‌فریم: {trade['tf']}
🔹 سمت: {trade['side']}

📌 نتیجه: —
📝 درس: —
"""
        await query.message.reply_text(text)
        context.user_data["trade_data"] = {}

# ----------------- ران کردن ربات -----------------
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("trade", start_trade))
    app.add_handler(CallbackQueryHandler(button_handler))

    app.run_polling()

if __name__ == "__main__":
    main()
