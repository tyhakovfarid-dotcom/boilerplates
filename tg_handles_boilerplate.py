from tg_utils_boilerplate import safe_edit
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from database_boilerplate import log_write

async def hello_world(user_id, query, context):
    keyboard = [
        [InlineKeyboardButton("menu", callback_data="menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await safe_edit(
        query,
        "если вы это видите значит бот работаеn",
        reply_markup=reply_markup)
    log_write(user_id, "hello_world")


async def menu(user_id, query, context):
    keyboard = [
        [InlineKeyboardButton("hello world", callback_data="work")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await safe_edit(
        query,
        "это меню и да тут зацикленно",
        reply_markup=reply_markup
    )

# и тут тоже была кошка пингвик