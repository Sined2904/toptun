import control_base as cb
from decouple import config
import re

PLAN_ONE_DAY = float(config("PLAN_ONE_DAY"))
COUNT_DAY = float(config("COUNT_DAY")) 
PLAN = float(PLAN_ONE_DAY*COUNT_DAY)

def generate_text_to_add_result(id_user_tg):
    try:
        user = cb.get_user(id_user_tg)
        name_user_all = user.fio.split(' ')
        name_user = f'{name_user_all[0]} {name_user_all[1]}'
        day = cb.get_distance_any_day_for_user(id_user_tg)
        escaped_day = str(day).replace('.', '\.')
        all_dist = cb.get_distance_all_for_user(id_user_tg)
        escaped_all_dist = str(all_dist).replace('.', '\.')
        escaped_plan = str(PLAN).replace('.', '\.')
        text = f'*{name_user}* \n' \
            f'Я преодолел\/ла дистанцию:\n' \
            f'👣Сегодня: *{escaped_day}*км \n' \
            f'🎯За весь период: *{escaped_all_dist}* из *{escaped_plan}* км \n'
        procent = round((all_dist/PLAN*100), 2)
        escaped_procent = str(procent).replace('.', '\.')
        text += f'📈Результат: *{escaped_procent}*% '
        return text
    except Exception:
        raise Exception


def generate_text_and_send_to_report_personal():
    try:
        text = ''
        all_users = cb.get_all_user()
        text += '*Персональный результат:*\n'
        filtered_users = [u for u in all_users if sum([a.distance for a in u.results]) > 0]
        for i, u in enumerate(filtered_users):
            distance = sum([a.distance for a in u.results])
            fio = u.fio if isinstance(u.fio, str) and u.fio else ''
            name = re.sub(r'\b(\w+)\b\s+\b(\w+)\w*\b\s+\b(\w)\w*\b', r'\2 \1', fio)
            text += f'{i + 1}. *{name}* {distance}км/ '
            target = PLAN - distance
            if target >= 0:
                text += f'до цели {target}км.\n'
            else:
                text += f'сверхцели {abs(target)}км.\n'
        return text
    except Exception:
        raise Exception