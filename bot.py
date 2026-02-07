import telebot
import config
import reve

bot = telebot.TeleBot(config.tg_token)

@bot.message_handler(content_types=['text'])
def generate_img(message):
    reve.generate(message.text, 'result.png')
    bot.send_chat_action(message.chat.id, 'typing')
    bot.send_photo(message.chat.id, open("result.png", 'rb'))

bot.infinity_polling()