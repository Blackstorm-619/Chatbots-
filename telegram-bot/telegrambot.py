import os
import requests
import datetime
import feedparser
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "<b>🤖 Bot Features:</b>\n\n"
        "<b>/start</b> - Welcome message\n"
        "<b>/time</b> - Show current time\n"
        "<b>/quote</b> - Get a motivational quote\n"
        "<b>/crypto &lt;symbol&gt;</b> - Get current crypto price (e.g., /crypto BTC)\n"
        "<b>/weather &lt;city&gt;</b> - Get weather info (e.g., /weather Delhi)\n"
        "<b>/news</b> - Get top headlines\n"
        "<b>/today</b> - Get today’s date & day info\n"
        "<b>/fact</b> - Get a fun random fact\n"
    )
    await update.message.reply_text(help_text, parse_mode="HTML")
# /today command
async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now()
    date_str = now.strftime("%A, %d %B %Y")
    await update.message.reply_text(f"📅 Today is {date_str}")
# /fact command
async def fact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        res = requests.get("https://uselessfacts.jsph.pl/random.json?language=en")
        data = res.json()
        await update.message.reply_text(f"🤓 Fun Fact:\n{data['text']}")
    except Exception as e:
        await update.message.reply_text(f"❌ Fact API Error: {e}")

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! I'm your multi-tool bot. Use /help to explore features.")

# /time command
async def time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    await update.message.reply_text(f"⏰ Current time: {now}")

# /quote command
async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        res = requests.get("https://zenquotes.io/api/random")
        data = res.json()[0]
        await update.message.reply_text(f"💡 \"{data['q']}\" — {data['a']}")
    except Exception as e:
        await update.message.reply_text(f"❌ Quote API Error: {e}")

# /crypto <symbol>
async def crypto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("⚠️ Please provide a coin symbol like /crypto BTC")
        return
    coin = context.args[0].lower()
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=inr"
        res = requests.get(url).json()
        if coin in res:
            price = res[coin]['inr']
            await update.message.reply_text(f"💰 {coin.upper()} price: ₹{price}")
        else:
            await update.message.reply_text("❌ Coin not found.")
    except Exception as e:
        await update.message.reply_text(f"❌ Crypto API Error: {e}")

# /weather <city>
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("🌤 Please provide a city. Example: /weather Delhi")
        return
    city = " ".join(context.args)
    try:
        res = requests.get(f"https://wttr.in/{city}?format=3")
        await update.message.reply_text(res.text)
    except Exception as e:
        await update.message.reply_text(f"❌ Weather Error: {e}")

# /news command
async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        feed = feedparser.parse("https://feeds.feedburner.com/ndtvnews-top-stories")
        headlines = [f"📰 {entry.title}\n{entry.link}" for entry in feed.entries[:5]]
        await update.message.reply_text("\n\n".join(headlines))
    except Exception as e:
        await update.message.reply_text(f"❌ News Error: {e}")

# Main App Setup
if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("time", time))
    app.add_handler(CommandHandler("quote", quote))
    app.add_handler(CommandHandler("crypto", crypto))
    app.add_handler(CommandHandler("weather", weather))
    app.add_handler(CommandHandler("news", news))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("today", today))
    app.add_handler(CommandHandler("fact", fact))
    


    print("🚀 Telegram bot running...")
    app.run_polling()
