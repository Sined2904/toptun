from decouple import config
import telebot
import control_base as cb
import re
from generate_text import generate_text_to_add_result, generate_text_and_send_to_report_personal

SECRET_TOKEN = config("SECRET_TOKEN") 
print(SECRET_TOKEN)
ADMINS_ID = list(map(int, config("ADMINS_ID").split(',')))
print(ADMINS_ID)
WHO_SEND_MESSAGE_ABOUT_ERR = config("WHO_SEND_MESSAGE_ABOUT_ERR") 

all_content_types = ['text','photo','audio', 'document','video','voice','sticker','location','contact','venue','animation']
users_content_types = ['text','photo']

bot = telebot.TeleBot(SECRET_TOKEN)


@bot.message_handler(commands=['start'])
def wake_up(message):
    if message.chat.type == 'private':
        user = cb.get_user(message.from_user.id)
        if user is None:
            bot.send_message(
                chat_id=message.chat.id,
                text='Я помогу зарегистрировать тебя. Напиши свою фамилию и имя?')
            bot.register_next_step_handler(message, add_user_from_bot)  
        else:
            bot.send_message(
                chat_id=message.chat.id, 
                text=f'Ты уже участвуешь! Отправляй результаты своих '
                    'успехов в общий чат, тогда '
                    'я зафиксирую их!')
    else:
        user = cb.get_user(message.from_user.id)
        if user is None:
            bot.reply_to(message, text=f'Не могу найти тебя в списке( Напиши мне в личные сообщения /start и я тебя зарегистрирую')
            return
        bot.reply_to(message, 'Ты в деле!')


def add_user_from_bot(message):
    fio = message.text
    bot.send_message(chat_id=message.chat.id, text='За какую команду ты будешь участвовать? Напиши только цифру!')
    teams = cb.get_all_team()
    text = 'Список команд: \n'
    for team in teams:
        text += f'№{team.id} {team.name}\n'
    bot.send_message(chat_id=message.chat.id, text=text)
    bot.register_next_step_handler(message, add_user_from_bot_command, fio) 


def add_user_from_bot_command(message, fio_in):
    team_id = message.text
    fio = fio_in
    tg_name = message.from_user.username
    achievement = 1
    tg_id = message.chat.id
    cb.add_user(tg_id, tg_name, team_id, fio, achievement)
    bot.send_message(chat_id=message.chat.id, text='Все хорошо, ты добавлен в список')


@bot.message_handler(content_types=users_content_types)
def over_message_from_user(message):
    try:    
        id_user_tg = message.from_user.id
        result = False
        if message.content_type == 'text': 
            if message.text.lower().startswith('ходьба'): #если сообщение начинается с "ходьба", отправляем его на проверку
                result = check_key_word_and_add_result(message.text.lower(), id_user_tg) #проверка описания/сообщения на соответвсие "Ходьба Х км"
            if message.text.lower() == 'результат':
                text = generate_text_and_send_to_report_personal()
                bot.reply_to(message, text, ) #parse_mode='MarkdownV2'
        if message.content_type == 'photo':
            if message.caption.lower().startswith('ходьба'): #если описание к фото начинается с "ходьба", отправляем его на проверку
                result = check_key_word_and_add_result(message.caption.lower(), id_user_tg) #проверка описания/сообщения на соответвсие "Ходьба Х км"
        if result is True:
            text = generate_text_to_add_result(id_user_tg)
            bot.reply_to(message, text, parse_mode='MarkdownV2')
    except Exception as err:
        bot.send_message(WHO_SEND_MESSAGE_ABOUT_ERR, f'{str(err)}')



def check_key_word_and_add_result(message, id_user_tg):
    pattern = r'^ходьба\s+\d+(?:[\.,]\d+)?\s*км$'
    match1 = re.match(pattern, message.strip())
    if bool(match1) == True:
        match2 = re.search(r'\b(\d+(?:[.,]\d+)?)', message)
        number_str = match2.group(1)
        kilometers = float(number_str.replace(',', '.'))
        cb.add_result(id_user_tg, kilometers)
        return True
    else:
        return False

    '''
    print(message.caption)
     or :
        if message.caption is None:
            #bot.reply_to(message, 'Фото это хорошо, но надо написать сколько КМ')
'''


def main():
    bot.infinity_polling()
    

if __name__ == '__main__':
    main()


