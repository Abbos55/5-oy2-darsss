from telebot import TeleBot
from telebot.types import Message

bot=TeleBot('8905020962:AAHw5Mri6Vz-HLdavMMUXkWEOaOzQNgTUMU')

@bot.message_handler(commands=['start'])
def reaction_to_start(message: Message):
    chat_id = message.chat.id
    print(chat_id)
    bot.send_message(chat_id, "Assalomu alaykum botga hush kelibsiz")


@bot.message_handler(commands=['help'])
def reaction_to_help(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Adminga murojaat qiling 👉 @axi0424")


@bot.message_handler(commands=['support'])
def reaction_to_support(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Telegramim: abbosbek \nTelefon: +998888380424")


@bot.message_handler(commands=['stop'])
def reaction_to_stop(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Bot toxtatildi")


@bot.message_handler(content_types=[ 'text', 'photo', 'video', 'document', 'voice', 'sticker'
])
def reaction_to_text(message: Message):
    from_chat_id = message.chat.id

    chat_ids=[
        -5167424390
    ]
    for chat_id in chat_ids:
        bot.copy_message(chat_id, from_chat_id, message.message_id)

bot.infinity_polling()