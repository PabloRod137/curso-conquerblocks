from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Tu token aquí:
TOKEN = "TU_TOKEN_AQUI"

# Comando /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_firstname = update.effective_user.first_name
    await update.message.reply_text(
        f"¡Hola {user_firstname}! 👋 Soy el asistente virtual de la gestoría. "
        "Puedes escribirme para pedir una cita, enviar documentos o consultar algo."
    )

# Responder a cualquier mensaje de texto (de momento solo repite)
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensaje = update.message.text
    await update.message.reply_text(
        f"He recibido tu mensaje: \"{mensaje}\".\n(Pronto podré ayudarte con eso 😉)"
    )

# Configuración del bot
app = ApplicationBuilder().token(TOKEN).build()

# Handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

print("✅ Bot en marcha...")
app.run_polling()
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "TU_TOKEN_AQUI"


# Palabras clave por categoría
palabras_cita = ["cita", "reunión", "quedar", "agendar"]
palabras_declaracion = ["declaración", "renta", "impuestos"]
palabras_factura = ["factura", "recibo", "comprobante"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("¡Hola! Soy RoberBot. ¿En qué puedo ayudarte hoy?")

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.lower()
    print(f"Mensaje recibido: {texto}")  # Para depurar

    if any(palabra in texto for palabra in palabras_cita):
        respuesta = "¿Qué día y hora prefieres para tu cita?"
    elif any(palabra in texto for palabra in palabras_declaracion):
        respuesta = "¿Podrías enviarme los documentos necesarios para la declaración?"
    elif any(palabra in texto for palabra in palabras_factura):
        respuesta = "¿Quieres recibir o enviar una factura?"
    else:
        respuesta = "Lo siento, aún no entiendo eso. Estoy aprendiendo poco a poco 😉."

    await update.message.reply_text(respuesta)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
    app.run_polling()