from telegram.error import BadRequest

#ну это лучше не трогайте оно для редактирования сообщения пример использования в тг хендлерс

async def safe_edit(query, text, reply_markup=None):
    try:
        await query.edit_message_text(text, reply_markup=reply_markup)
    except BadRequest as e:
        if "Message is not modified" in str(e):
            pass  # Игнорируем, если сообщение не изменилось
        else:
            raise e

# и снова тут была кошка пингвин