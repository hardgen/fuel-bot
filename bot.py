import telebot

TOKEN = "8392535357:AAFh_K8gMS5YYtgtbvykHa-bMF7Qcyx3Fss"
bot = telebot.TeleBot(TOKEN)

user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,
    "🚛 Привет! Я считаю расход топлива.\nНапиши /расчет чтобы начать.")

@bot.message_handler(commands=['расчет'])
def rashet(message):
    user_data[message.chat.id] = {}
    bot.send_message(message.chat.id, 
    "Введи расход пустого авто (л/100км):\nПример: 20.5")
    bot.register_next_step_handler(message, get_rashod)

def get_rashod(message):
    user_data[message.chat.id]['rashod'] = float(message.text)
    bot.send_message(message.chat.id,
    "Введи вес груза столбиком (каждое значение с новой строки):\n12.3\n8.5\n15.0")
    bot.register_next_step_handler(message, get_ves)

def get_ves(message):
    vesa = message.text.strip().split('\n')
    user_data[message.chat.id]['vesa'] = [float(v) for v in vesa]
    bot.send_message(message.chat.id,
    "Введи километраж столбиком (каждое значение с новой строки):\n500\n300\n800")
    bot.register_next_step_handler(message, get_km)

def get_km(message):
    data = user_data[message.chat.id]
    km_list = message.text.strip().split('\n')
    km_list = [float(k) for k in km_list]
    rashod = data['rashod']
    vesa = data['vesa']

    if len(vesa) != len(km_list):
        bot.send_message(message.chat.id,
        "❌ Количество значений веса и км не совпадает! Начни заново /расчет")
        return

    result = "✅ Результаты:\n\n"
    for i, (ves, km) in enumerate(zip(vesa, km_list), 1):
        norma_1km = (rashod + ves * 0.40) / 100
        itogo = norma_1km * km
        result += (f"#{i}\n"
                  f"⚖️ Груз: {ves}т | 🛣 Путь: {km}км\n"
                  f"📍 Норма/км: {norma_1km:.4f}л\n"
                  f"⛽ Итого: {itogo:.1f}л\n\n")

    total = sum([(rashod + ves * 0.40) / 100 * km 
                 for ves, km in zip(vesa, km_list)])
    result += f"📊 Итого по всем маршрутам: {total:.1f}л"
    bot.send_message(message.chat.id, result)

bot.polling()