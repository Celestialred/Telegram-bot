from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

def get_info(option):
    messages = {
        "price": """💰 *Price List*

Hello! For the current price list, please contact us directly:  
👉 @Sharifshakeel_1206

We accept the following payment methods:
- *Binance / Crypto* (USDT preferred)  
- If you don't have Binance, search *"Ar-pay"* on Google.  
Buy a gift card and use it to pay for your key.

Thank you!""",

        "trial": """🧪 *Trial Keys*

Hello! We are glad to have you here to test our kernel mod.  
Unfortunately, we do not have trial keys at the moment.  

Trial keys are usually posted in the channel.  
👉 Please subscribe to [our channel](https://t.me/ghostcorekernel) to stay updated.

Trials will be posted every once in a while.  
Thank you.""",

        "resellers": """📦 *Official Resellers*

Hello sir/madam, these are the *ONLY OFFICIAL Resellers* for our kernel mod:

- `@Sharifshakeel_1206`  
- `@RyanRe22`  

❗ Any other person claiming to sell our mod is a *scammer*.  
We will *not take responsibility* if you fall victim to a scam.  
Please *confirm before purchasing* any keys.

If more resellers are added, they will be updated here.  
Thank you!""",

        "devices": """📱 *Supported Devices*

Our cheat currently supports *only rooted Android devices*.  

Supported brands include:  
Xiaomi, Poco, OnePlus, Nubia, Motorola, Realme, Samsung, and others with compatible kernels.

*Kernel Support:*  
- GKI Devices: `5.10`, `5.15`, `6.16`  
- Non-GKI (Xiaomi/Mi/Poco/Redmi): `4.14`, `4.19`  
- `5.4` is under development.

We are working on expanding support. Stay tuned!""",

        "games": """🕹️ *Other Games*

We are currently working on support for the following games:

- Free Fire  
- PUBG  
- Bloodstrike  
- Delta Force  
- Arena Breakout  
- Fortnite  
- CODM WARZONE  

Stay tuned for updates!""",

        "nonroot": """🚫 *Non-Rooted Devices*

We are working on adding cheats for *non-rooted devices*.  
This takes more effort and will cost more than rooted devices.

We recommend *rooting your device* for:
- Better safety  
- Improved performance  
- Lower chance of bans

*Note:* Non-rooted options are not guaranteed to be safe.""",

        "ios": """🍏 *iOS Support*

We are working hard on adding *iOS cheats*.  
Our goal is to provide the best experience for iOS users.

Development takes time to ensure safety and stability.  
Stay tuned for future updates!"""
    }

    return messages.get(option, "❓ Unknown option selected.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💰 Price List", callback_data="price")],
        [InlineKeyboardButton("🧪 Trial Keys", callback_data="trial")],
        [InlineKeyboardButton("📦 Resellers", callback_data="resellers")],
        [InlineKeyboardButton("📱 Supported Devices", callback_data="devices")],
        [InlineKeyboardButton("🕹️ Other Games", callback_data="games")],
        [InlineKeyboardButton("🚫 Non-rooted Devices", callback_data="nonroot")],
        [InlineKeyboardButton("🍏 iOS", callback_data="ios")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Welcome! Please choose an option:", reply_markup=reply_markup)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    response = get_info(query.data)
    await query.edit_message_text(text=response, parse_mode="Markdown")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    print("✅ Bot is running...")
    app.run_polling()
