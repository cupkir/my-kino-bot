import telebot, urllib.parse
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

t1 = '8855787882:'
t2 = 'AAG3oOkLx3YRdmx'
t3 = 'JY9j2Zkoh9lDaHadhKdc'

bot = telebot.TeleBot(t1 + t2 + t3)
user_states = {}

AD_LINK_1 = "https://t.me"
AD_LINK_2 = "https://ya.ru"

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "🍿 Привет! Напиши название любого фильма, и я найду его!")

@bot.message_handler(func=lambda message: True)
def search_movie(message):
    movie_name = message.text.strip()
    user_id = message.from_user.id
    user_states[user_id] = {"adv1": False, "adv2": False, "movie": movie_name}
    show_advertising_menu(message.chat.id, user_id)

def show_advertising_menu(chat_id, user_id):
    state = user_states.get(user_id, {"adv1": False, "adv2": False, "movie": ""})
    movie = state["movie"]
    markup = InlineKeyboardMarkup(row_width=1)
    
    status1 = "✅ Просмотрено" if state["adv1"] else "📢 Посмотреть Рекламу 1"
    markup.add(InlineKeyboardButton(status1, url=AD_LINK_1))
    if not state["adv1"]:
        markup.add(InlineKeyboardButton("▶️ Подтвердить Рекламу 1", callback_data="check_1"))
        
    status2 = "✅ Просмотрено" if state["adv2"] else "📢 Посмотреть Рекламу 2"
    markup.add(InlineKeyboardButton(status2, url=AD_LINK_2))
    if state["adv1"] and not state["adv2"]:
        markup.add(InlineKeyboardButton("▶️ Подтвердить Рекламу 2", callback_data="check_2"))
        
    if state["adv1"] and state["adv2"]:
        encoded_name = urllib.parse.quote(movie)
        player_url = f"https://kinobox.tv{encoded_name}"
        markup.add(InlineKeyboardButton("🎬 СМОТРЕТЬ ФИЛЬМ", url=player_url))
        text = f"🎉 Твой фильм «{movie}» готов к просмотру!"
    else:
        text = f"🔍 Фильм «{movie}» найден!\n\nПосмотри 2 рекламы, чтобы открыть плеер."

    bot.send_message(chat_id, text, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data in ["check_1", "check_2"])
def callback_inline(call):
    user_id = call.from_user.id
    if user_id not in user_states: return

    if call.data == "check_1":
        user_states[user_id]["adv1"] = True
    elif call.data == "check_2":
        if user_states[user_id]["adv1"]:
            user_states[user_id]["adv2"] = True
        else: return
            
    bot.delete_message(call.message.chat.id, call.message.message_id)
    show_advertising_menu(call.message.chat.id, user_id)

bot.infinity_polling()
