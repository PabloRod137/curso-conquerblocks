from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "TU_TOKEN_AQUI"
  # ← Muy importante: tiene que estar entre ' '

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("¡Hola! Soy RoberBot. ¿En qué puedo ayudarte hoy?")

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.lower()
    print(f"Recibido: {texto}")  # Depuración en consola

    if "cita" in texto:
        await update.message.reply_text("He detectado la palabra 'cita'. ¡Genial!")
    elif "factura" in texto:
        await update.message.reply_text("Detecté que quieres algo de 'factura'.")
    elif "renta" in texto or "declaración" in texto:
        await update.message.reply_text("Hablamos de 'renta' o 'declaración', ¿verdad?")
    else:
        await update.message.reply_text("No entendí eso, pero estoy aprendiendo. 😉")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
    app.run_polling()
