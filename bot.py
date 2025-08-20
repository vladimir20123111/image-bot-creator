import telebot
from config import API_TOKEN
tbot = telebot.TeleBot(API_TOKEN)

# Handle '/start' and '/help'
@tbot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    tbot.reply_to(message, "если хотите саздать картину , напишите /create")

@tbot.message_handler(commands=['create'])
def get_prompt(message):
    prompt = tbot.send_message(message, "напишите каким будет картина")

@tbot.message_handler(func=lambda message: True)
def handle_message(call):   
    tbot.answer_callback_query(call.id, "создаётся")

tbot.infinity_polling()