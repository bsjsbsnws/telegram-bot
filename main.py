import telebot

# Initialize the bot with your token
API_TOKEN = 'YOUR_API_TOKEN_HERE'
bot = telebot.TeleBot(API_TOKEN)

# Handler for stars button
@bot.callback_query_handler(func=lambda call: call.data == 'stars')
def handle_stars(call):
    bot.send_message(call.message.chat.id, 'Stars button pressed!')

# Handler for premium button
@bot.callback_query_handler(func=lambda call: call.data == 'premium')
def handle_premium(call):
    bot.send_message(call.message.chat.id, 'Premium button pressed!')

# Handler for sale button
@bot.callback_query_handler(func=lambda call: call.data == 'sale')
def handle_sale(call):
    bot.send_message(call.message.chat.id, 'Sale button pressed!')

# Start polling
if __name__ == '__main__':
    bot.polling(none_stop=True)