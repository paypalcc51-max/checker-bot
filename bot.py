import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! Tu bot de pruebas está funcionando."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Comandos disponibles:\n/start - Iniciar\n/help - Ayuda"
    )

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("Falta TELEGRAM_BOT_TOKEN")
    

        "🏠 AIRBNB\nhttps://www.airbnb.com\n\n"
        "🚗 UBER\nhttps://www.uber.com\n\n"
        "🍔 UBER EATS\nhttps://www.ubereats.com\n\n"
        "💳 PAGOS\nPagos mediante Stripe Checkout."
    )
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.run_polling()

if __name__ == "__main__":
    main()
