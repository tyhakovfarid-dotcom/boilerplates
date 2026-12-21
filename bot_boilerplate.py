from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from database_boilerplate import get_token
from tg_handles_boilerplate import hello_world, menu

token = get_token()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("начать работу", callback_data="work")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Привет! Выбирай действие:", reply_markup=reply_markup)


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    await query.answer()

    if query.data == 'work':
        await hello_world(user_id, query, context)

    if query.data == "menu":
        await menu(user_id, query, context)

def main():
    #оно работает лучше не трогайте я сам взял с гайда
    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    print("Бот запущен...")
    application.run_polling()


if __name__ == '__main__':
    main()

#и да здесь была кошка пингвин