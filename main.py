import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from config import main_token, hihidna_id, ss_group_id, ortogonals, creator_id, test_chat
from random import randint, choice
import user_actions
import schedule
import time
from threading import Thread
import re
import json
from requests import post


vk_session = vk_api.VkApi(token=main_token)
longpoll = VkBotLongPoll(vk_session, group_id=hihidna_id)
session_api = vk_session.get_api()

iq_index, ec_change_groups, cur_cre, meme_limit = 0, 0, 0, 0  # cre = creature, cur = current, prev = previous
cre_index, funny_functions, cur_cre_name, video_limit = 1, 1, 1, 1  # ndc = new_day_cre
cre_name_index, pic_every_hour, prev_cre_user, audio_limit = 2, 2, 2, 2
limit_index, bot_prefix, new_day_cre, pic_limit = 3, 3, 3, 3
cre_name, ndc_cmd = 4, 4
backup_type, backup_groups = 5, 6

type_of_groups = {'groups_name': {'meme_groups': 'для мемов', 'video_groups': 'для видео', 'audio_groups': 'для аудио',
                                  'wall_groups': 'для постов', 'pic_groups': 'для пикч', 'cre_groups': 'для зверьков'},
                  'eng_cmds': {'m': 'meme_groups', 'p': 'pic_groups', 'v': 'video_groups',
                               'a': 'audio_groups', 'w': 'wall_groups', 'c': 'cre_groups',
                               'meme': 'meme_groups', 'picture': 'pic_groups', 'video': 'video_groups',
                               'audio': 'audio_groups', 'wall': 'wall_groups', 'creature': 'cre_groups'},
                  'rus_cmds': {'мемов': 'meme_groups', 'видео': 'video_groups',
                               'аудио': 'audio_groups', 'пикч': 'pic_groups'},
                  'full_random_media': {'мемов': 'meme_groups', 'пикч': 'pic_groups',
                                        'видео': 'video_groups', 'аудио': 'audio_groups'},
                  'single_media': {'мем': 'meme_groups', 'аудио': 'audio_groups',
                                   'видео': 'video_groups', 'пикча': 'pic_groups', 'пост': 'wall_groups'},
                  'num_of_group': ('1', '2', '3', '4', '5', '6', '7', '8', '9', '10',
                                   '11', '12', '13', '14', '15', '16', '17', '18', '19', '20'),
                  'amount': {'пачка': 5, 'тачка': 10}}

chat_settings = {'Доступ к действиям с группами': {0: 'Все', 1: 'Только админы'},
                 'Игровой режим': {0: 'Выключен', 1: 'Включен'}}
who_list = ('Определенно это', 'Это точно не', 'Твоя мама мне сказала, что это')
zero = '0'
max_groups_num = 20
easter_eggs_count = 9
cur_common_cre = zero
cur_common_cre_name = zero
last_chat_id = 1
chat_count = 1
count_govna = 0
chat_info = dict()
users_info = dict()

with open('user_data.txt', 'r', encoding='UTF-8') as file:
    users_info_list = file.readlines()
    for i in range(len(users_info_list)):
        users_info_list[i] = users_info_list[i].strip("\n").split("|")
        users_info_list[i][1] = int(users_info_list[i][1])
        users_info[int(users_info_list[i][0])] = [users_info_list[i][j] for j in range(1, len(users_info_list[0]))]
        users_info[int(users_info_list[i][0])].append({'meme_groups': 0, 'video_groups': 0, 'audio_groups': 0, 'pic_groups': 0})
    print('initial users_info =', users_info)

with open('chat_data.txt', 'r', encoding='UTF-8-sig') as file:
    chat_info_list = file.readlines()
    for i in range(len(chat_info_list)):
        chat_info_list[i] = chat_info_list[i].strip("\n").split("<>")
    for i in range(len(chat_info_list)):

        cfg_list, cfg_index = [], 1
        first_dict, meme_index = {}, 2
        second_dict, vid_index = {}, 3
        third_dict, audio_index = {}, 4
        fourth_dict, wall_posts_index = {}, 5
        fifth_dict, pic_index = {}, 6
        sixth_dict, cre_groups_index = {}, 7
        eggs_list, eggs_index = [], 8

        first_list = chat_info_list[i][meme_index].split("|")
        second_list = chat_info_list[i][vid_index].split("|")
        third_list = chat_info_list[i][audio_index].split("|")
        fourth_list = chat_info_list[i][wall_posts_index].split("|")
        fifth_list = chat_info_list[i][pic_index].split("|")
        sixth_list = chat_info_list[i][cre_groups_index].split("|")

        for element in (chat_info_list[i][cfg_index].split("|")):
            cfg_list.append(element)
        for k in range(0, len(cfg_list)-2):
            cfg_list[k] = int(cfg_list[k])

        for k in range(0, len(first_list)-1, 2):
            first_dict[int(first_list[k])] = {'offset': int(first_list[k + 1])}
        for k in range(0, len(second_list)-1, 2):
            second_dict[int(second_list[k])] = {'offset': int(second_list[k+1])}
        for k in range(0, len(third_list)-1, 2):
            third_dict[int(third_list[k])] = {'offset': int(third_list[k+1])}
        for k in range(0, len(fourth_list)-1, 2):
            fourth_dict[int(fourth_list[k])] = {'offset': int(fourth_list[k+1])}
        for k in range(0, len(fifth_list)-1, 2):
            fifth_dict[int(fifth_list[k])] = {'offset': int(fifth_list[k+1])}
        for k in range(0, len(sixth_list)-1, 2):
            sixth_dict[int(sixth_list[k])] = {'offset': int(sixth_list[k+1])}

        if chat_info_list[i][eggs_index]:
            for element in (chat_info_list[i][eggs_index].split("|")):
                eggs_list.append(int(element))

        chat_info[int(chat_info_list[i][0])] = {'chat_cfg': cfg_list,
                                                'meme_groups': first_dict,
                                                'video_groups': second_dict,
                                                'audio_groups': third_dict,
                                                'wall_groups': fourth_dict,
                                                'pic_groups': fifth_dict,
                                                'cre_groups': sixth_dict,
                                                'easter_eggs': eggs_list}
        chat_info[int(chat_info_list[i][0])]['cre_info'] = ['0', '0', 0, False, False, '', list]
        last_chat_id = int(chat_info_list[i][0])
    print('chat_info =', chat_info)
    print('last_chat_id =', last_chat_id)


'''
1<>1|1|0||Зверек<><><><><><><>
2<>1|1|0||Зверек<>-168831805|0|-164082190|0|-157645793|0|-92337511|0|-159487342|0|-161642411|0|-129440544|0<><>-184203297|0|-157576550|0|-186561032|0|-170888783|0|-182256314|0|-110225755|0<><>-170888783|0<>-184203297|0|-157576550|0|-186561032|0|-170888783|0|-182256314|0<>
3<>0|1|0||Зверек<><><><><><><>
'''

def send_carousel(chat_id):
    session_api.messages.send(chat_id=chat_id, message="stas", template= f"""{"type": "carousel",
    "elements": ["photo-181495911_457244442", "photo-181495911_457244442", "photo-181495911_457244442"]}""", random_id=0)

def send_text(chat_id, text):
    session_api.messages.send(chat_id=chat_id, message=text, random_id=0)


def send_media(chat_id, amount, groups_dict, group_type, is_random=0, user_id=0):
    global chat_info
    if groups_dict:
        if group_type == 'meme_groups' or group_type == 'pic_groups':
            media, group_id, media_count = user_actions.find_picture(groups_dict, amount=amount, random=is_random)
        elif group_type == 'video_groups':
            media, group_id, media_count = user_actions.find_video(groups_dict, amount=amount, random=is_random)
        elif group_type == 'audio_groups':
            media, group_id, media_count = user_actions.find_audio(groups_dict, amount=amount, random=is_random)
        else:
            media, group_id, media_count = user_actions.find_wall(groups_dict)

        if is_random != 2:
            # print(json.dumps({'type': "message", 'owner_id': -hihidna_id,
            #                   'peer_id': 2000000000 + chat_id, 'conversation_message_id': msg_id}))
            # session_api.messages.send(chat_id=chat_id, message=f'rabotau', random_id=0,
            #                           forward=json.dumps({'peer_id': 2000000000 + chat_id,
            #                                               'conversation_message_ids': [msg_id]}))

            # content_source = json.dumps({'type': "message", 'owner_id': -hihidna_id, 'peer_id': 0,
            #                              'conversation_message_id': msg_id}) update['object']['from_id'])['upload_url']
            # pfile = post(json.dumps(session_api.photos.getMessagesUploadServer(peer_id=0, files={'photo': open('python.jpg', 'rb')})))
            # print(pfile)
            # photo = session_api.photos.saveMessagesPhoto(server=pfile['server'], photo=pfile['photo'], hash=pfile['hash'])[0]
            # session_api.messages.send(chat_id=chat_id, random_id=0, message='@public{abs(group_id)} (группа)',
            #                           attachment='photo%s_%s' % (user_id, photo['id']))
            session_api.messages.send(chat_id=chat_id, message=f'@public{abs(group_id)} (группа)',
                                      attachment=media, random_id=0)
        else:
            session_api.messages.send(chat_id=chat_id, attachment=media, random_id=0)
        if media_count:
            for groups, count in media_count.items():
                chat_info[chat_id][group_type][groups]['count'] = count
    else:
        send_text(chat_id, f"Групп {type_of_groups['groups_name'][group_type]} нет")


def send_creature(chat_id):
    creature_pic, group_id = user_actions.find_creature(chat_info[chat_id]['cre_groups'])
    if creature_pic != zero:
        session_api.messages.send(chat_id=chat_id, message=f"@public{abs(group_id)} ({chat_info[chat_id]['chat_cfg'][cre_name]} дня)",
                                  attachment=creature_pic, random_id=0)
    else:
        send_text(chat_id, f'Зверька дня не будет...\n@public{abs(group_id)} (группа) (на всякий случай)')
    return creature_pic


def send_my_creature(chat_id, picture_id, name):
    session_api.messages.send(chat_id=chat_id, message=f'{name}:', attachment=picture_id, random_id=0)


def iq_counter():
    chance = randint(0, 100)
    if 99 > chance > 89:
        user_iq = randint(121, 200)
    elif chance >= 100:
        user_iq = 1000
    elif chance == 0:
        user_iq = -1
    elif 26 > chance > 0:
        user_iq = randint(10, 60)
    else:
        user_iq = randint(61, 120)
    return user_iq


def change_creature_name(chat_id, original_msg):
    numbers = re.sub("[a-zA-Zа-яА-Я]", "", original_msg)
    letters = re.sub("[0-9]", "", original_msg)
    if len(original_msg) > 100:
        send_text(chat_id, 'Сликом много букв...')
        return False
    elif not letters.replace(' ', '').isalpha() and not numbers.replace(' ', '').isdigit():
        send_text(chat_id, 'Только буквы, цифры и пробелы')
        return False
    else:
        words = original_msg.split(' ')
        original_msg = ''
        for i in range(len(words)):
            if i > 1:
                if i != len(words) - 1:
                    original_msg = original_msg + (words[i]) + ' '
                else:
                    original_msg = original_msg + (words[i])
        return original_msg


def user_data_create(user_id):  # Добавление нового пользователя/создание новой строки в базе данных
    print('\ncreate user')
    with open('user_data.txt', 'a', encoding='UTF-8') as file:
        global users_info
        users_info[user_id] = [zero, zero, zero, {'meme_groups': 0, 'video_groups': 0, 'audio_groups': 0, 'pic_groups': 0}]  # Лимиты можно в словать
        file.writelines(str(user_id) + "|" + zero + "|" + zero + '|' + zero + "\n")


def chat_data_create(last_chat_id, amount):
    print('\ncreate 10 chat_ids')
    with open('chat_data.txt', 'a', encoding='UTF-8') as file:
        global chat_info
        for i in range(last_chat_id+1, last_chat_id+amount+1):
            file.writelines(str(i) + "<>0|1|0||Зверек<><><><><><><>" + "\n")
            chat_info[i] = {'chat_cfg': [0, 1, 0, '', 'Зверек'], 'meme_groups': {}, 'video_groups': {}, 'audio_groups': {},
                            'wall_groups': {}, 'pic_groups': {}, 'cre_groups': {}, 'easter_eggs': [], 'cre_info': ['0', '0', 0, True, False, '', []]}


def user_file_rewrite():
    print('\ndelete write')
    with open('user_data.txt', 'w', encoding='UTF-8') as file:
        global users_info
        for key, value in users_info.items():
            file.writelines(str(key) + "|")
            for i in range(len(value)-1):
                if i != len(value) - 2:
                    file.writelines(str(value[i]) + "|")
                else:
                    file.writelines(str(value[i]) + "\n")


def chat_file_rewrite():
    with open('chat_data.txt', 'w', encoding='UTF-8') as file:
        global chat_info
        for chat_id, info in chat_info.items():
            file.writelines(str(chat_id) + "<>")
            for info_type, lists_or_dicts in info.items():
                if info_type == 'chat_cfg' or info_type == 'easter_eggs':
                    for i in range(len(lists_or_dicts)):
                        if not lists_or_dicts:
                            lists_or_dicts = ['']
                        if i != len(lists_or_dicts) - 1:
                            file.writelines(str(lists_or_dicts[i]) + "|")
                        else:
                            file.writelines(str(lists_or_dicts[i]))
                elif info_type != 'cre_info':
                    for j in range(0, len(list(lists_or_dicts))):
                        if j != len(list(lists_or_dicts)) - 1:
                            file.writelines(str(list(lists_or_dicts)[j]) + "|" + str(lists_or_dicts[list(lists_or_dicts)[j]]['offset']) + "|")
                        else:
                            file.writelines(str(list(lists_or_dicts)[j]) + "|" + str(lists_or_dicts[list(lists_or_dicts)[j]]['offset']))
                if info_type != 'easter_eggs' and info_type != 'cre_info':
                    file.writelines("<>")
                elif info_type == 'easter_eggs':
                    file.writelines("\n")


'''
1<>1|1|0||Зверек<><><><><><><>
2<>1|1|0||Зверек<>-168831805|0|-164082190|0|-157645793|0|-92337511|0|-159487342|0|-161642411|0|-129440544|0<><>-184203297|0|-157576550|0|-186561032|0|-170888783|0|-182256314|0|-110225755|0<><>-170888783|0<>-184203297|0|-157576550|0|-186561032|0|-170888783|0|-182256314|0<>
3<>0|1|0||Зверек<><><><><><><>
'''


def users_info_delete(user_info_index):
    global users_info
    inactive_users = []
    for key, value in users_info.items():
        if value[cre_index] == zero:
            inactive_users.append(key)
        else:
            value[user_info_index] = zero
    for user in inactive_users:
        del users_info[user]
    user_file_rewrite()
    print('users_info =', users_info)


def chat_info_update(chat_id, chat_info_type, event, chat_info_index=None, new_info=None, info_type_2=None):
    print('\nchat_info update')
    global chat_info
    print('chat_info = ', chat_info)

    if event == 'add':
        if len(chat_info[chat_id][chat_info_type]) < max_groups_num:
            if type(new_info) == int:
                if new_info in chat_info[chat_id][chat_info_type]:
                    group = session_api.groups.getById(group_id=-new_info)[0]
                    print(group)
                    send_text(chat_id, f"Группа \"{group['name']}\" уже есть в списке {type_of_groups['groups_name'][chat_info_type]}")
                else:
                    backup_copy(chat_id, chat_info_type, chat_info[chat_id][chat_info_type])
                    chat_info[chat_id][chat_info_type][new_info] = {'offset': 0}
                    chat_file_rewrite()
                    group = session_api.groups.getById(group_id=-new_info)[0]
                    send_text(chat_id, f"Группа {type_of_groups['groups_name'][chat_info_type]} \"{group['name']}\" добавлена")
            elif new_info.isdigit():
                backup_copy(chat_id, chat_info_type, chat_info[chat_id][chat_info_type])
                group = session_api.groups.getById(group_id=int(new_info))[0]
                chat_info[chat_id][chat_info_type][-group['id']] = {'offset': 0}
                chat_file_rewrite()
                send_text(chat_id, f"Группа {type_of_groups['groups_name'][chat_info_type]} \"{group['name']}\" добавлена")
            else:
                try:
                    backup_copy(chat_id, chat_info_type, chat_info[chat_id][chat_info_type])
                    group = user_actions.find_group(new_info)
                    chat_info[chat_id][chat_info_type][-group['id']] = {'offset': 0}
                    chat_file_rewrite()
                    send_text(chat_id, f"Группа {type_of_groups['groups_name'][chat_info_type]} \"{group['name']}\" добавлена")
                except IndexError:
                    send_text(chat_id, f'Групп с таким названием не найдено')
        else:
            send_text(chat_id, f'Набран максимум ({max_groups_num} групп)')

    elif event == 'change':
        chat_info[chat_id][chat_info_type][chat_info_index] = new_info
        chat_file_rewrite()

    elif event == 'delete':
        if chat_info_index > len(chat_info[chat_id][chat_info_type]):
            send_text(chat_id, f"Группы {type_of_groups['groups_name'][chat_info_type]} с таким номером нет")
        else:
            backup_copy(chat_id, chat_info_type, chat_info[chat_id][chat_info_type])
            group = session_api.groups.getById(group_id=-(list(chat_info[chat_id][chat_info_type])[chat_info_index-1]))[0]
            del chat_info[chat_id][chat_info_type][list(chat_info[chat_id][chat_info_type])[chat_info_index-1]]
            chat_file_rewrite()
            send_text(chat_id, f"Группа {type_of_groups['groups_name'][chat_info_type]} \"{group['name']}\" удалена")

    elif event == 'view':
        group_list = f"Группы {type_of_groups['groups_name'][chat_info_type]}:\n"
        if not chat_info[chat_id][chat_info_type]:
            group_list += 'Групп нет'
        else:
            i = 0
            group = session_api.groups.getById(group_ids=','.join(map(lambda x: str(abs(x)), list(chat_info[chat_id][chat_info_type]))))
            print(len(group), group)
            for key, value in chat_info[chat_id][chat_info_type].items():
                i += 1
                if value['offset'] == 0:
                    group_list += f"{i}. @public{abs(key)} ({group[i-1]['name']})\n"
                else:
                    group_list += f"{i}. @public{abs(key)} ({group[i-1]['name']}) (сдвиг на {value['offset']})\n"
        send_text(chat_id, group_list)

    elif event == 'copy':
        if chat_info_index is None:
            if len(chat_info[chat_id][info_type_2]) + len(chat_info[chat_id][chat_info_type]) <= max_groups_num:
                backup_copy(chat_id, info_type_2, chat_info[chat_id][info_type_2])
                chat_info[chat_id][info_type_2].update(chat_info[chat_id][chat_info_type])
                chat_file_rewrite()
                send_text(chat_id, f"Все группы {type_of_groups['groups_name'][chat_info_type]} скопированы в группы {type_of_groups['groups_name'][info_type_2]}")
            else:
                send_text(chat_id, f'Скопировать не получится, в сумме в списках должно быть не больше {max_groups_num} групп')
        else:
            if chat_info_index > len(chat_info[chat_id][chat_info_type]):
                send_text(chat_id, f"Группы {type_of_groups['groups_name'][chat_info_type]} с таким номером нет")
            else:
                chat_info_update(chat_id, info_type_2, event='add', new_info=list(chat_info[chat_id][chat_info_type])[chat_info_index - 1])

    elif event == 'view all':  # Мемы - Видео - Аудио - Посты - Пикчи - Зверьки
        group_list = ''
        for key, value in chat_info[chat_id].items():
            if (key in type_of_groups['groups_name'] and key != 'cre_groups') or (key == 'cre_groups' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1):
                group_list += f"\nГруппы {type_of_groups['groups_name'][key]}:\n"
                if not value:
                    group_list += 'Групп нет'
                else:
                    i = 0
                    for key_2, value_2 in value.items():
                        i += 1
                        group_list += f'{i} @public{abs(key_2)} (группа) '
        send_text(chat_id, group_list)

    elif event == 'clear all':
        backup_copy(chat_id, chat_info_type, chat_info[chat_id][chat_info_type])
        chat_info[chat_id][chat_info_type] = {}
        chat_file_rewrite()
        send_text(chat_id, f"Все группы {type_of_groups['groups_name'][chat_info_type]} удалены")

    elif event == 'backup':
        if chat_info[chat_id]['cre_info'][backup_type]:
            chat_info[chat_id][chat_info[chat_id]['cre_info'][backup_type]] = chat_info[chat_id]['cre_info'][backup_groups].copy()
            chat_file_rewrite()
            send_text(chat_id, f"Последнее действие отменено, группы {type_of_groups['groups_name'][chat_info[chat_id]['cre_info'][backup_type]]} восстановлены")
            chat_info[chat_id]['cre_info'][backup_type] = ''
        else:
            send_text(chat_id, 'Новых действий с группами не было')

    elif event == 'change offset':
        if chat_info_index > len(chat_info[chat_id][chat_info_type]):
            send_text(chat_id, f"Группы {type_of_groups['groups_name'][chat_info_type]} с таким номером нет")
        else:
            group_id = list(chat_info[chat_id][chat_info_type])[chat_info_index - 1]
            if 'count' in chat_info[chat_id][chat_info_type][group_id]:
                media_count = {group_id: chat_info[chat_id][chat_info_type][group_id]['count']}
            else:
                group = {group_id: chat_info[chat_id][chat_info_type][group_id]}
                if chat_info_type == 'meme_groups' or chat_info_type == 'pic_groups' or chat_info_type == 'cre_groups':
                    media, group_id, media_count = user_actions.find_picture(group, amount=1, random=0)
                elif chat_info_type == 'video_groups':
                    media, group_id, media_count = user_actions.find_video(group, amount=1, random=0)
                elif chat_info_type == 'audio_groups':
                    media, group_id, media_count = user_actions.find_audio(group, amount=1, random=0)
                else:
                    media, group_id, media_count = user_actions.find_wall(group)

            group = session_api.groups.getById(group_id=-group_id)[0]
            if media_count[group_id] > new_info:
                chat_info[chat_id][chat_info_type][group_id]['offset'] = new_info
                chat_file_rewrite()
                send_text(chat_id, f"Для группы \"{group['name']}\" установлен сдвиг на {new_info}")
            else:
                if chat_info_type == 'meme_groups' or chat_info_type == 'pic_groups' or chat_info_type == 'cre_groups':
                    media_name = 'картинок'
                else:
                    media_name = type_of_groups['groups_name'][chat_info_type].replace('для ', '')
                if chat_info_type != 'wall_groups':
                    send_text(chat_id, f"Слишком большой сдвиг, общее количество {media_name} в основном альбоме группы \"{group['name']}\" = {media_count[group_id]-1}")
                else:
                    send_text(chat_id, f"Слишком большой сдвиг, общее количество {media_name} на стене группы \"{group['name']}\" = {media_count[group_id]-1}")

    elif event == 'main chat copy all':
        chat_info[chat_id]['meme_groups'] = chat_info[ortogonals]['meme_groups'].copy()
        chat_info[chat_id]['video_groups'] = chat_info[ortogonals]['video_groups'].copy()
        chat_info[chat_id]['audio_groups'] = chat_info[ortogonals]['audio_groups'].copy()
        chat_info[chat_id]['wall_groups'] = chat_info[ortogonals]['wall_groups'].copy()
        chat_info[chat_id]['pic_groups'] = chat_info[ortogonals]['pic_groups'].copy()
        chat_info[chat_id]['cre_groups'] = chat_info[ortogonals]['cre_groups'].copy()
        chat_file_rewrite()


def backup_copy(chat_id, media_type, groups_dict):
    global chat_info
    chat_info[chat_id]['cre_info'][backup_type] = media_type
    chat_info[chat_id]['cre_info'][backup_groups] = groups_dict.copy()


def group_check(chat_id, msg_info, group_type, group_event):
    for key, value in msg_info:
        if key == 'message':
            if value['attachments']:
                if value['attachments'][0]['type'] == 'wall':
                    group_id = value['attachments'][0]['wall']['from_id']
                    print(group_id)
                    if group_id < 0:
                        chat_info_update(chat_id, group_type, event=group_event, new_info=group_id)


def send_from_unique_group(chat_id, amount, media_type, group_index, is_random=0):
    print('unique')
    global chat_info
    if group_index > len(chat_info[chat_id][media_type]):
        send_text(chat_id, f"Группы {type_of_groups['groups_name'][media_type]} с таким номером нет")
    else:
        send_media(chat_id, amount=amount, group_type=media_type, is_random=is_random,
                   groups_dict={list(chat_info[chat_id][media_type])[group_index - 1]:
                                chat_info[chat_id][media_type][list(chat_info[chat_id][media_type])[group_index - 1]]})


def iq_check(chat_id, user_iq, iq_event):
    if iq_event == 'my iq':
        if 0 < user_iq < 201:
            send_text(chat_id, 'Твой iq = ' + str(user_iq))
        elif user_iq == -1:
            send_text(chat_id, 'Твой iq = 0\nPathetic')
        else:
            send_text(chat_id, 'Твой iq невероятно высок\nТы гений!')
    else:
        if 0 < user_iq < 201:
            send_text(chat_id, 'Его iq = ' + str(user_iq))
        elif user_iq == -1:
            send_text(chat_id, 'Его iq = 0\nPathetic')
        else:
            send_text(chat_id, 'Его iq невероятно высок!\nЭтот человек гений!')


def get_user_info(chat_id, user_id, user_info_index, info_event, new_name=None):
    global chat_info
    global users_info

    if user_id in users_info:
        user_data = users_info[user_id][user_info_index]
        if user_data == 0:  # случай для int айкью
            user_data = zero
    else:
        user_data_create(user_id)
        user_data = zero

    if user_data != zero:
        if info_event == 'my iq' or info_event == 'other person iq':
            iq_check(chat_id, user_data, info_event)
        elif info_event == 'take new creature':
            cre_buffer, cre_name_buffer = chat_info[chat_id]['cre_info'][cur_cre], chat_info[chat_id]['cre_info'][cur_cre_name]
            chat_info[chat_id]['cre_info'][cur_cre], chat_info[chat_id]['cre_info'][cur_cre_name] = users_info[user_id][cre_index], users_info[user_id][cre_name_index]
            users_info[user_id][cre_index], users_info[user_id][cre_name_index] = cre_buffer, cre_name_buffer
            user_file_rewrite()
        elif info_event == 'look at my creature':
            send_my_creature(chat_id, user_data, users_info[user_id][cre_name_index])
        elif info_event == 'change name':
            users_info[user_id][cre_name_index] = new_name
            user_file_rewrite()
            send_text(chat_id, f'Теперь твоего питомца зовут {users_info[user_id][cre_name_index]}!')

    elif info_event == 'take new creature':
        cre_buffer, cre_name_buffer = chat_info[chat_id]['cre_info'][cur_cre], chat_info[chat_id]['cre_info'][cur_cre_name]
        chat_info[chat_id]['cre_info'][cur_cre], chat_info[chat_id]['cre_info'][cur_cre_name] = users_info[user_id][cre_index], users_info[user_id][cre_name_index]
        users_info[user_id][cre_index], users_info[user_id][cre_name_index] = cre_buffer, cre_name_buffer
        user_file_rewrite()

    elif user_info_index == iq_index:
        user_data = iq_counter()
        users_info[user_id][iq_index] = user_data
        user_file_rewrite()
        iq_check(chat_id, user_data, info_event)

    elif user_info_index == cre_index:
        if info_event == 'look at my creature' or info_event == 'change name':
            send_text(chat_id, 'Питомца нет(')


def admin_check(chat_id, user_id):
    members = session_api.messages.getConversationMembers(peer_id=2000000000+chat_id)['items']
    for user in members:
        if user['member_id'] == user_id:
            return user['is_admin']


def limits_reset():
    global users_info
    for user, info in users_info.items():
        info[limit_index] = {'meme_groups': 0, 'video_groups': 0, 'audio_groups': 0, 'pic_groups': 0}


def common_cre_spawn():
    global chat_info
    global cur_common_cre
    global cur_common_cre_name

    chat_ids_buffer = []
    for chat_id, info in chat_info.items():
        print('cur_cre =', info['cre_info'][cur_cre])
        if info['cre_info'][cur_cre] != zero:
            chat_ids_buffer.append(chat_id)
    print('chat_ids_buffer =', chat_ids_buffer)
    if chat_ids_buffer:
        selected_chat = choice(chat_ids_buffer)
        cur_common_cre = chat_info[selected_chat]['cre_info'][cur_cre]
        cur_common_cre_name = chat_info[selected_chat]['cre_info'][cur_cre_name]
        chat_info[selected_chat]['cre_info'][cur_cre] = zero
        chat_info[selected_chat]['cre_info'][cur_cre_name] = zero


def mailing_list_send():
    global chat_info
    for chat_id, value in chat_info.items():
        if value['chat_cfg'][pic_every_hour] == 1:
            send_media(chat_id, amount=1, groups_dict=chat_info[chat_id]['meme_groups'], group_type='meme_groups')


def count_govna_reset():
    global count_govna
    count_govna = 0


def random_time_creature(chat_id):
    global chat_info
    send_text(test_chat, f'{[chat_id]} пихаем зверька')
    chat_info[chat_id]['cre_info'][cur_cre] = send_creature(chat_id)
    chat_info[chat_id]['cre_info'][cur_cre_name] = chat_info[chat_id]['chat_cfg'][cre_name]
    chat_info[chat_id]['cre_info'][ndc_cmd] = False
    if chat_info[chat_id]['cre_info'][new_day_cre]:
        chat_info[chat_id]['cre_info'][prev_cre_user] = 0
    chat_info[chat_id]['cre_info'][new_day_cre] = True
    return schedule.CancelJob


def random_time_generator():
    global chat_info
    for chat_id, info in chat_info.items():
        if info['chat_cfg'][funny_functions] == 1 and chat_info[chat_id]['cre_groups'] and chat_id != 12 \
                and chat_id != 15 and chat_id != 16 and chat_id != 17 and chat_id != 18 and chat_id != 19 \
                and chat_id != 20:
            schedule.every(0).to(360).minutes.do(random_time_creature, chat_id)


def chat_sending():
    try:
        # Время увеличено на 1 час из-за времени на ноутбуке
        schedule.every().day.at("10:00").do(random_time_generator)
        schedule.every().day.at("09:50").do(common_cre_spawn)  # Зверька на общий стол
        schedule.every().day.at("07:30").do(limits_reset)
        schedule.every().day.at("07:00").do(users_info_delete, user_info_index=iq_index)
        schedule.every().day.at("07:00").do(count_govna_reset)

        while True:
            schedule.run_pending()
            time.sleep(1)
    except:
        try:
            send_text(test_chat, 'беда в chat_sending')
            print('\n---------------------------Беды---------------------------\n')
            time.sleep(1)
            return chat_sending()
        except:
            print('\n---------------------------Беды-номер-два---------------------------\n')
            time.sleep(1)
            return chat_sending()


def chat_listening():
    try:
        for event in longpoll.listen():
            if event.type == VkBotEventType.MESSAGE_NEW and event.from_chat:

                global chat_info, users_info, original_msg, cur_common_cre, cur_common_cre_name, chat_count, last_chat_id, con_id

                msg = event.message.text.lower()
                chat_id = event.chat_id
                user_id = event.message.from_id
                con_id = event.message.conversation_message_id
                msg_items = event.obj.items()

                print(f"[{chat_id}] {msg}")
                print('msg_items =', msg_items)
                print('con_id =', con_id)

                if msg.startswith(chat_info[chat_id]['chat_cfg'][bot_prefix]):  # chat_info[chat_id]['chat_cfg'][bot_prefix]
                    if chat_info[chat_id]['chat_cfg'][bot_prefix]:  # chat_info[chat_id]['chat_cfg'][bot_prefix]
                        msg = msg.replace(chat_info[chat_id]['chat_cfg'][bot_prefix], '')  # chat_info[chat_id]['chat_cfg'][bot_prefix]

                    if msg.startswith('пачка') or msg.startswith('тачка'):
                        words = msg.split(' ')
                        # пачка media
                        if len(words) == 2 and words[1] in type_of_groups['full_random_media']:
                            if user_id not in users_info:
                                user_data_create(user_id)
                            if words[0] == 'тачка' and users_info[user_id][limit_index][type_of_groups['full_random_media'][words[1]]] < 200:
                                send_media(chat_id, amount=10, is_random=2,
                                           groups_dict=chat_info[chat_id][type_of_groups['full_random_media'][words[1]]],
                                           group_type=type_of_groups['full_random_media'][words[1]])
                                users_info[user_id][limit_index][type_of_groups['full_random_media'][words[1]]] += 10
                            elif words[0] == 'пачка':
                                send_media(chat_id, amount=5, is_random=2,
                                           groups_dict=chat_info[chat_id][type_of_groups['full_random_media'][words[1]]],
                                           group_type=type_of_groups['full_random_media'][words[1]])
                                users_info[user_id][limit_index][type_of_groups['full_random_media'][words[1]]] += 2
                            else:
                                send_text(chat_id, f"Лимит полностью рандомных тачек "
                                                   f"{type_of_groups['groups_name'][type_of_groups['rus_cmds'][words[1]]]} на день исчерпан")
                        # пачка media r
                        # elif len(words) == 3:
                        #     if words[2] == '1' and words[1] in type_of_groups['rus_cmds']:
                        #         send_media(chat_id, amount=type_of_groups['amount'][words[0]], is_random=1,
                        #                    groups_dict=chat_info[chat_id][type_of_groups['rus_cmds'][words[1]]],
                        #                    group_type=type_of_groups['rus_cmds'][words[1]])
                        #     elif words[2] == '0' and words[1] in type_of_groups['rus_cmds']:
                        #         send_media(chat_id, amount=type_of_groups['amount'][words[0]], is_random=0,
                        #                    groups_dict=chat_info[chat_id][type_of_groups['rus_cmds'][words[1]]],
                        #                    group_type=type_of_groups['rus_cmds'][words[1]])
                        # пачка media n
                        elif len(words) == 3 and words[1] in type_of_groups['rus_cmds'] and words[2] in type_of_groups['num_of_group']:
                            send_from_unique_group(chat_id, amount=type_of_groups['amount'][words[0]],
                                                   media_type=type_of_groups['rus_cmds'][words[1]], group_index=int(words[2]), is_random=1)
                        # пачка media 0 группа n
                        # elif len(words) == 5 and words[1] in type_of_groups['rus_cmds'] \
                        #         and words[2] == '0' and words[3] == 'группа' and words[4] in type_of_groups['num_of_group']:
                        #     send_from_unique_group(chat_id, amount=type_of_groups['amount'][words[0]],
                        #                            media_type=type_of_groups['rus_cmds'][words[1]], group_index=int(words[4]), is_random=0)

                    elif msg in type_of_groups['single_media']:
                        # for key, value in event.obj.items():
                        #     if key == 'message':
                        #         msg_id = value['conversation_message_id']
                        #         break
                        send_media(chat_id, amount=1, groups_dict=chat_info[chat_id][type_of_groups['single_media'][msg]],
                                   group_type=type_of_groups['single_media'][msg], user_id=user_id)  # , msg_id=msg_id

                    elif msg.startswith('мем') or msg.startswith('видео') or msg.startswith('аудио') \
                            or msg.startswith('пост') or msg.startswith('пикча'):
                        words = msg.split(' ')
                        if len(words) == 2 and words[1] in type_of_groups['num_of_group']:  # media n
                            send_from_unique_group(chat_id, amount=1, media_type=type_of_groups['single_media'][words[0]], group_index=int(words[1]))

                    elif msg.startswith('_кто') and user_id == creator_id:  # Ну да, доработать параметр disable_mentions АААААААААААААААААААААААААА
                        send_text(chat_id, choice(who_list) + '@id')

                    elif (msg == 'новый зверек дня' or msg == 'новый зверёк дня') \
                            and chat_info[chat_id]['chat_cfg'][funny_functions] == 1 and admin_check(chat_id, user_id):
                        if not chat_info[chat_id]['cre_info'][ndc_cmd]:
                            chat_info[chat_id]['cre_info'][cur_cre] = send_creature(chat_id)
                            chat_info[chat_id]['cre_info'][cur_cre_name] = chat_info[chat_id]['chat_cfg'][cre_name]
                            chat_info[chat_id]['cre_info'][new_day_cre] = True
                            chat_info[chat_id]['cre_info'][ndc_cmd] = True
                        else:
                            send_text(chat_id, 'Нового зверька дня нельзя призвать больше одного раза в день')

                    elif msg == 'взять зверька с общего стола' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        if cur_common_cre == zero:
                            send_text(chat_id, 'Зверьков пока нет, всех разобрали')
                        else:
                            if user_id not in users_info:
                                user_data_create(user_id)
                            cre_buffer, cre_name_buffer = users_info[user_id][cre_index], users_info[user_id][cre_name_index]
                            users_info[user_id][cre_index], users_info[user_id][cre_name_index] = cur_common_cre, cur_common_cre_name
                            cur_common_cre, cur_common_cre_name = cre_buffer, cre_name_buffer
                            user_file_rewrite()
                            send_text(chat_id, 'Теперь у тебя есть новый питомец с:')

                    elif msg == 'взять зверька' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        if user_id == chat_info[chat_id]['cre_info'][prev_cre_user] and chat_info[chat_id]['cre_info'][new_day_cre]:
                            send_text(chat_id, 'Тебе зверька дня пока нельзя, ты вчера брал с:')
                        elif chat_info[chat_id]['cre_info'][cur_cre] == zero:
                            send_text(chat_id, 'Зверьков пока нет, всех разобрали')
                        else:
                            get_user_info(chat_id, user_id, cre_index, info_event='take new creature')
                            send_text(chat_id, 'Теперь у тебя есть новый питомец с:')
                            if chat_info[chat_id]['cre_info'][new_day_cre]:
                                chat_info[chat_id]['cre_info'][prev_cre_user] = user_id
                                chat_info[chat_id]['cre_info'][new_day_cre] = False

                    elif msg == 'взять стол' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1 and 8 not in chat_info[chat_id]['easter_eggs']:
                        if chat_info[chat_id]['cre_info'][cur_cre] == zero:
                            chat_info[chat_id]['cre_info'][cur_cre] = users_info[user_id][cre_index]
                            chat_info[chat_id]['cre_info'][cur_cre_name] = users_info[user_id][cre_name_index]
                        else:
                            cur_common_cre = users_info[user_id][cre_index]
                            cur_common_cre_name = users_info[user_id][cre_name_index]
                        users_info[user_id][cre_index] = 'photo-186076633_457242105'
                        users_info[user_id][cre_name_index] = 'охуенный стол из дерева'
                        chat_info[chat_id]['easter_eggs'].append(8)
                        chat_file_rewrite()
                        send_text(chat_id, 'Ты взял стол!\n...??????')

                    elif (msg == 'мой зверек' or msg == 'мой зверёк' or msg == 'мой питомец') \
                            and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        get_user_info(chat_id, user_id, cre_index, info_event='look at my creature')

                    elif (msg == 'зверек' or msg == 'зверёк' or msg == 'питомец') and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        for key, value in event.obj.items():
                            if key == 'message':
                                print(key)
                                if 'reply_message' in value:
                                    user_reply_id = value['reply_message']['from_id']
                                    get_user_info(chat_id, user_reply_id, cre_index, info_event='look at my creature')
                                    break
                                if value['fwd_messages']:
                                    user_reply_id = value['fwd_messages'][0]['from_id']
                                    get_user_info(chat_id, user_reply_id, cre_index, info_event='look at my creature')
                                    break

                    elif msg == 'айкью' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        for key, value in event.obj.items():
                            if key == 'message':
                                if 'reply_message' in value:
                                    user_reply_id = value['reply_message']['from_id']
                                    get_user_info(chat_id, user_reply_id, iq_index, info_event='other person iq')
                                    break
                                if value['fwd_messages']:
                                    user_reply_id = value['fwd_messages'][0]['from_id']
                                    get_user_info(chat_id, user_reply_id, iq_index, info_event='other person iq')
                                    break

                    elif msg == 'включить игровой режим' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=funny_functions, new_info=1)
                        send_text(chat_id, 'Игровой режим включен')
                    elif (msg == 'выключить игровой режим' or msg == 'отключить игровой режим') and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=funny_functions, new_info=0)
                        send_text(chat_id, 'Игровой режим выключен')

                    # elif msg == 'включить рассылку' and admin_check(chat_id, user_id):
                    #     chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=pic_every_hour, new_info=1)
                    #     send_text(chat_id, 'Рассылка включена')
                    # elif msg == 'выключить рассылку' and admin_check(chat_id, user_id):
                    #     chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=pic_every_hour, new_info=0)
                    #     send_text(chat_id, 'Рассылка выключена')

                    elif msg == 'включить полный доступ' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=ec_change_groups, new_info=1)
                        send_text(chat_id, 'Теперь все могут изменять список групп')
                    elif (msg == 'выключить полный доступ' or msg == 'отключить полный доступ') and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=ec_change_groups, new_info=0)
                        send_text(chat_id, 'Теперь только админы могут изменять список групп')

                    elif msg.startswith('имя зверька дня ') and chat_info[chat_id]['chat_cfg'][funny_functions] == 1 and admin_check(chat_id, user_id):
                        words = event.message.text
                        words = words.replace(chat_info[chat_id]['chat_cfg'][bot_prefix], '')
                        words = words.split(' ')
                        if 2 <= len(words[3]) <= 10 and words[3].isalpha():
                            chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=cre_name, new_info=words[3])
                            send_text(chat_id, f'Теперь зверька дня будут звать {words[3]}!')
                        else:
                            send_text(chat_id, 'Недопустимое имя, можно только слово из 2-10 букв')

                    elif msg.startswith('add ') and (admin_check(chat_id, user_id) or chat_info[chat_id]['chat_cfg'][ec_change_groups] == 1):
                        words = msg.split(' ')
                        # add media
                        if len(words) == 2 and words[1] in type_of_groups['eng_cmds']:
                            group_check(chat_id, event.obj.items(), type_of_groups['eng_cmds'][words[1]], group_event='add')
                        # add media link     [club132980298|@deanim]
                        elif len(words) == 3 and words[1] in type_of_groups['eng_cmds'] and words[2].startswith('[club'):
                            words[2] = words[2].split('|')[0]
                            words[2] = words[2].replace('[club', '')
                            chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='add', new_info=words[2])
                        # add media group_name
                        elif 3 <= len(words) <= 10 and words[1] in type_of_groups['eng_cmds']:
                            group_name = ''
                            for i in range(2, len(words)):
                                group_name += words[i] + " "
                            print(group_name)
                            chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='add', new_info=group_name)

                    elif msg == 'view all':
                        chat_info_update(chat_id, chat_info_type=zero, event='view all')

                    elif msg.startswith('view '):  # view media
                        words = msg.split(' ')
                        if len(words) == 2:
                            if words[1] in type_of_groups['eng_cmds']:
                                chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='view')

                    elif msg.startswith('delete ') and (chat_info[chat_id]['chat_cfg'][ec_change_groups] == 1 or admin_check(chat_id, user_id)):  # delete media n
                        words = msg.split(' ')
                        if len(words) == 3:
                            if words[1] in type_of_groups['eng_cmds'] and words[2] in type_of_groups['num_of_group']:
                                chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='delete', chat_info_index=int(words[2]))

                    elif msg.startswith('copy ') and (admin_check(chat_id, user_id) or chat_info[chat_id]['chat_cfg'][ec_change_groups] == 1):
                        words = msg.split(' ')
                        if len(words) == 4:  # copy a to v
                            if words[1] in type_of_groups['eng_cmds'] and words[2] == 'to' \
                                    and words[3] in type_of_groups['eng_cmds'] and words[1] != words[3]:
                                chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]],
                                                 event='copy', info_type_2=type_of_groups['eng_cmds'][words[3]])
                        if len(words) == 5:  # copy media n to media
                            if words[1] in type_of_groups['eng_cmds'] and words[2] in type_of_groups['num_of_group'] \
                                    and words[3] == 'to' and words[4] in type_of_groups['eng_cmds'] and words[1] != words[4]:
                                chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='copy',
                                                 chat_info_index=int(words[2]), info_type_2=type_of_groups['eng_cmds'][words[4]])

                    elif msg.startswith('clear ') and (admin_check(chat_id, user_id) or chat_info[chat_id]['chat_cfg'][ec_change_groups] == 1):  # clear media
                        words = msg.split(' ')
                        if len(words) == 2 and admin_check(chat_id, user_id):
                            if words[1] in type_of_groups['eng_cmds']:
                                chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='clear all')

                    elif msg == 'ctrl z' and (admin_check(chat_id, user_id) or chat_info[chat_id]['chat_cfg'][ec_change_groups] == 1):
                        chat_info_update(chat_id, zero, event='backup')

                    elif msg.startswith('set ') and (admin_check(chat_id, user_id) or chat_info[chat_id]['chat_cfg'][ec_change_groups] == 1):  # set media n offset num
                        words = msg.split(' ')
                        if len(words) == 5 and words[1] in type_of_groups['eng_cmds'] \
                                and words[2] in type_of_groups['num_of_group'] and words[3] == 'offset' and words[4].isdigit:
                            chat_info_update(chat_id, type_of_groups['eng_cmds'][words[1]], event='change offset',
                                             chat_info_index=int(words[2]), new_info=int(words[4]))

                    elif msg == 'начальный комплект групп' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type=zero, event='main chat copy all')
                        send_text(chat_id, 'Установлен начальный комплект групп')
                        chat_info_update(chat_id, chat_info_type=zero, event='view all')

                    elif msg.startswith('try ') and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        msg = msg.replace('try ', '')
                        if user_id >= 0:
                            user_data = session_api.users.get(user_ids=user_id)[0]
                            user_name = user_data['first_name'][0] + '. ' + user_data['last_name']
                        else:
                            group = session_api.groups.getById(group_ids=-user_id)[0]
                            user_name = group['name']

                        chance = choice(['Удачно &#9989;', 'Неудачно &#10060;'])
                        send_text(chat_id, f'{user_name} - {msg} | {chance}')  # отключить упоминания

                    elif msg.startswith('имя зверька ') or msg.startswith('имя питомца ') and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        original_msg = event.message.text
                        original_msg = original_msg.replace(chat_info[chat_id]['chat_cfg'][bot_prefix], '')
                        new_name = change_creature_name(chat_id, original_msg)
                        if new_name:
                            get_user_info(chat_id, user_id, cre_index, info_event='change name', new_name=new_name)

                    elif (msg == 'зверек на столе' or msg == 'зверёк на столе') and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        if chat_info[chat_id]['cre_info'][cur_cre] == zero:
                            send_text(chat_id, 'Сейчас нет животных на столе')
                        else:
                            send_my_creature(chat_id, chat_info[chat_id]['cre_info'][cur_cre],
                                             f"Сейчас на столе {chat_info[chat_id]['cre_info'][cur_cre_name].lower()}")

                    elif (msg == 'зверек на общем столе' or msg == 'зверёк на общем столе') and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        if cur_common_cre == zero:
                            send_text(chat_id, 'Сейчас нет животных на общем столе')
                        else:
                            send_my_creature(chat_id, cur_common_cre, f"Сейчас на общем столе {cur_common_cre_name.lower()}")

                    elif msg == 'мой айкью' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        get_user_info(chat_id, user_id, iq_index, info_event='my iq')

                    elif msg == 'пасхалки' and chat_info[chat_id]['chat_cfg'][funny_functions] == 1:
                        send_text(chat_id, f"Найдено пасхалок {len(chat_info[chat_id]['easter_eggs'])}/{easter_eggs_count}")

                if msg == 'функции' or msg == chat_info[chat_id]['chat_cfg'][bot_prefix] + 'функции':
                    send_text(chat_id, 'Все функции в статье\nvk.com/@hihihidna-how-to-use')

                elif (msg == 'убрать префикс' or msg == chat_info[chat_id]['chat_cfg'][bot_prefix] + 'убрать префикс') \
                        and admin_check(chat_id, user_id):
                    chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=bot_prefix, new_info='')
                    send_text(chat_id, 'Префикс убран')

                elif (msg.startswith('установить префикс ') or msg.startswith(chat_info[chat_id]['chat_cfg'][bot_prefix] + 'установить префикс')) \
                        and admin_check(chat_id, user_id):
                    if msg.startswith(chat_info[chat_id]['chat_cfg'][bot_prefix]) and chat_info[chat_id]['chat_cfg'][bot_prefix]:
                        msg.replace(chat_info[chat_id]['chat_cfg'][bot_prefix], '')
                    words = msg.split(' ')
                    if len(words) == 3:
                        if len(words[2]) == 1 and re.search("[!._*/-]", words[2]):
                            chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=bot_prefix, new_info=words[2])
                            send_text(chat_id, f'Установлен префикс <{words[2]}>')
                        elif 1 <= len(words[2]) <= 7 and words[2].isalpha():
                            words[2] = words[2].lower() + " "
                            chat_info_update(chat_id, 'chat_cfg', event='change', chat_info_index=bot_prefix, new_info=words[2])
                            send_text(chat_id, f'Установлен префикс <{words[2]}>')
                        else:
                            send_text(chat_id, 'Недопустимый префикс, можно только !._*+/- или слово из 7 или меньше букв')
                    else:
                        send_text(chat_id, 'Недопустимый префикс')

                elif msg == 'настройки' or msg == chat_info[chat_id]['chat_cfg'][bot_prefix] + 'настройки':
                    settings = ''
                    i = 0
                    for key, value in chat_settings.items():
                        settings += f"{key}: {value[chat_info[chat_id]['chat_cfg'][i]]}\n"
                        if key == 'Игровой режим' and chat_info[chat_id]['chat_cfg'][i] == 1:
                            settings += f"Имя зверька дня: {chat_info[chat_id]['chat_cfg'][cre_name]}\n"
                        i += 1
                    if not chat_info[chat_id]['chat_cfg'][bot_prefix]:
                        settings = 'Префикс: Префикс убран\n' + settings
                    else:
                        settings = f"Префикс: <{chat_info[chat_id]['chat_cfg'][bot_prefix]}>\n" + settings
                    send_text(chat_id, settings)

                elif msg.startswith('скажи ') and (user_id == creator_id or 7 not in chat_info[chat_id]['easter_eggs']):  # скажи chat_id текст
                    original_msg = event.message.text
                    words = original_msg.split(' ')
                    if len(words) > 2:
                        if words[1].isdigit:
                            if int(words[1]) <= chat_count:
                                original_msg = original_msg.replace(words[0] + ' ' + words[1] + ' ', '')
                                send_text(int(words[1]), original_msg)
                                send_text(chat_id, f"Сообщение \"{original_msg}\" отправлено в другой чат с хихидной")
                                send_text(test_chat, f'есть пробитие {chat_id}')
                                if 7 not in chat_info[chat_id]['easter_eggs']:
                                    chat_info[chat_id]['easter_eggs'].append(7)
                                    chat_file_rewrite()
                                    send_text(chat_id, 'Пасхалка найдена!')

                #elif msg == 'карусель' and user_id == creator_id:
                #    send_carousel(chat_id)

                elif msg == 'удалить айкью' and (user_id == creator_id or 6 not in chat_info[chat_id]['easter_eggs']):
                    users_info_delete(iq_index)
                    send_text(chat_id, 'iq пользователей удалены')
                    send_text(test_chat, f'есть пробитие {chat_id}')
                    if 6 not in chat_info[chat_id]['easter_eggs']:
                        chat_info[chat_id]['easter_eggs'].append(6)
                        chat_file_rewrite()
                        send_text(chat_id, 'Пасхалка найдена!')

                elif msg == 'удалить лимит запросов' and (user_id == creator_id or 5 not in chat_info[chat_id]['easter_eggs']):
                    limits_reset()
                    send_text(chat_id, 'лимиты запросов удалены')
                    send_text(test_chat, f'есть пробитие {chat_id}')
                    if 5 not in chat_info[chat_id]['easter_eggs']:
                        chat_info[chat_id]['easter_eggs'].append(5)
                        chat_file_rewrite()
                        send_text(chat_id, 'Пасхалка найдена!')

                elif 'яйцо' in msg or 'яичко' in msg or 'egg' in msg:
                    send_text(chat_id, '&#129370;')
                    if 1 not in chat_info[chat_id]['easter_eggs']:
                        chat_info[chat_id]['easter_eggs'].append(1)
                        chat_file_rewrite()

                elif 'гордон' in msg:
                    send_text(chat_id, '&#129370;&#129370;')
                    if 2 not in chat_info[chat_id]['easter_eggs']:
                        chat_info[chat_id]['easter_eggs'].append(2)
                        chat_file_rewrite()

                elif 'пачка чипсов' in msg:
                    send_text(chat_id, 'чачка пипсов')
                    if 3 not in chat_info[chat_id]['easter_eggs']:
                        chat_info[chat_id]['easter_eggs'].append(3)
                        chat_file_rewrite()

                elif 'поползень' in msg:
                    send_text(chat_id, 'хаха попОлзень')
                    if 4 not in chat_info[chat_id]['easter_eggs']:
                        chat_info[chat_id]['easter_eggs'].append(4)
                        chat_file_rewrite()

                # elif msg == 'привет':  # Это переделать под приветсвие новеньких, причем лучше кастомное приветствие
                    # send_text(chat_id, 'Здарова')

                elif chat_id > chat_count:  # Нужно вести словарь с чатами и их активностью
                    chat_count = chat_id
                    send_text(test_chat, f'Примерное количество чатов = {chat_count}')
                    if chat_count > last_chat_id - 10:
                        send_text(test_chat, 'Количество бесед в файле увеличено на 10')
                        chat_data_create(last_chat_id, amount=10)

                elif user_id == 188326067:  # -190195384 188326067 doc  or fwd_msg
                    global count_govna
                    fwd_msg = False
                    msg_id = 0
                    attach = event.message.attachments
                    for key, value in event.obj.items():
                        if key == 'message':
                            if value['fwd_messages']:
                                fwd_msg = True
                    if attach:
                        if attach[0]['type'] == 'photo' or attach[0]['type'] == 'video' \
                                or attach[0]['type'] == 'wall' or attach[0]['type'] == 'story':
                            if count_govna < 1:
                                count_govna = count_govna + 1
                            elif count_govna == 1:
                                for key, value in event.obj.items():
                                    if key == 'message':
                                        msg_id = value['conversation_message_id']
                                        print(msg_id)
                                        break
                                print(msg_id)
                                session_api.messages.delete(peer_id=2000000000+chat_id,
                                                            conversation_message_ids=msg_id, delete_for_all=1)
                        print(count_govna)

                elif msg == 'альбом' and chat_id == test_chat:
                    picture = event.message.attachments
                    for key, value in event.obj.items():
                        if key == 'message':
                            if value['fwd_messages']:
                                if value['fwd_messages'][0]['attachments']:
                                    if value['fwd_messages'][0]['attachments'][0]['type'] == 'photo':
                                        picture_url = value['fwd_messages'][0]['attachments'][0]['photo']['sizes'][-5]['url']
                                        send_text(test_chat, f'Адрес картинки - {picture_url}')
                                        break
                                # -5 самый большой размер для всех фотографий не из альбомов вк
                                # -4 из альбомов вк
                                # to_group_albums папка для скачиваний фоток
                    if picture:
                        if picture[0]['type'] == 'photo':
                            picture_url = picture[0]['photo']['sizes'][-5]['url']
                            send_text(test_chat, f'Адрес картинки - {picture_url}')

                '''
                elif msg == 'альбом жмых':
                    picture = event.message.attachments('chat_id': chat_id)
                    print(picture)
                    saved_picture = user_actions.save_picture(user_actions.session_api, picture)
                    user_actions.album_update(user_actions.session_api, saved_picture)
                '''
    except Exception as err:
        try:
            send_text(test_chat, f'беда в chat_listening - {err}')
            print('\n---------------------------Беды---------------------------\n')
            time.sleep(1)
            return chat_listening()
        except:
            print('\n---------------------------Беды-номер-два---------------------------\n')
            time.sleep(1)
            return chat_listening()


if __name__ == '__main__':
    # Создаём два потока для каждого из методов
    t1 = Thread(target=chat_sending)
    t2 = Thread(target=chat_listening)

    t1.start()  # Запустили один метод на выполнение в потоке
    t2.start()  # Не дожидаясь окончания первого, запустили второй на выполнение в другом потоке

    t1.join()  # Теперь ждём завершения первого (второй при этом тоже выполняется)
    t2.join()

'''

                    elif msg == 'мем':
                        send_media(chat_id, amount=1, groups_type='meme_groups')
                    elif msg == 'обычная пачка мемов':
                        send_media(chat_id, amount=5, groups_type='meme_groups')
                    elif msg == 'обычная тачка мемов':
                        send_media(chat_id, amount=10, groups_type='meme_groups')

                    elif msg == 'видео':
                        send_media(chat_id, amount=1, groups_type='video_groups')
                    elif msg == 'обычная пачка видео':
                        send_media(chat_id, amount=5, groups_type='video_groups')
                    elif msg == 'обычная тачка видео':
                        send_media(chat_id, amount=10, groups_type='video_groups')

                    elif msg == 'песня':
                        send_media(chat_id, amount=1, groups_type='audio_groups')
                    elif msg == 'обычная пачка песен':
                        send_media(chat_id, amount=5, groups_type='audio_groups')
                    elif msg == 'обычная тачка песен':
                        send_media(chat_id, amount=10, groups_type='audio_groups')

                    elif msg == 'пикча':
                        send_media(chat_id, amount=1, groups_type='pic_groups')
                    elif msg == 'обычная пачка пикч':
                        send_media(chat_id, amount=5, groups_type='pic_groups')
                    elif msg == 'обычная тачка пикч':
                        send_media(chat_id, amount=10, groups_type='pic_groups')

                    elif msg == 'пост':
                        send_media(chat_id, amount=1, groups_type='wall_groups')
                        
                    
                    elif msg == 'добавить группу для мемов':
                        group_check(chat_id, event.obj.items(), 'meme_groups', group_event='add')
                    elif msg == 'добавить группу для видео':
                        group_check(chat_id, event.obj.items(), 'video_groups', group_event='add')
                    elif msg == 'добавить группу для аудио':
                        group_check(chat_id, event.obj.items(), 'audio_groups', group_event='add')
                    elif msg == 'добавить группу для постов':
                        group_check(chat_id, event.obj.items(), 'wall_groups', group_event='add')
                    elif msg == 'добавить группу для пикч':
                        group_check(chat_id, event.obj.items(), 'pic_groups', group_event='add')
                    elif msg == 'добавить группу для зверьков':
                        group_check(chat_id, event.obj.items(), 'cre_groups', group_event='add')

                    elif msg == 'удалить группу для мемов':
                        group_check(chat_id, event.obj.items(), 'meme_groups', group_event='delete')
                    elif msg == 'удалить группу для видео':
                        group_check(chat_id, event.obj.items(), 'video_groups', group_event='delete')
                    elif msg == 'удалить группу для аудио':
                        group_check(chat_id, event.obj.items(), 'audio_groups', group_event='delete')
                    elif msg == 'удалить группу для постов':
                        group_check(chat_id, event.obj.items(), 'wall_groups', group_event='delete')
                    elif msg == 'удалить группу для пикч':
                        group_check(chat_id, event.obj.items(), 'pic_groups', group_event='delete')
                    elif msg == 'удалить группу для зверьков':
                        group_check(chat_id, event.obj.items(), 'cre_groups', group_event='delete')

                    elif msg == 'посмотреть группы для мемов':
                        chat_info_update(chat_id, chat_info_type='meme_groups', event='view')
                    elif msg == 'посмотреть группы для видео':
                        chat_info_update(chat_id, chat_info_type='video_groups', event='view')
                    elif msg == 'посмотреть группы для аудио':
                        chat_info_update(chat_id, chat_info_type='audio_groups', event='view')
                    elif msg == 'посмотреть группы для постов':
                        chat_info_update(chat_id, chat_info_type='wall_groups', event='view')
                    elif msg == 'посмотреть группы для пикч':
                        chat_info_update(chat_id, chat_info_type='pic_groups', event='view')
                    elif msg == 'посмотреть группы для зверьков':
                        chat_info_update(chat_id, chat_info_type='cre_groups', event='view')
                    elif msg == 'посмотреть все группы':
                        chat_info_update(chat_id, chat_info_type=zero, event='view all')

                    elif msg == 'удалить все группы для мемов' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type='meme_groups', event='clear all')
                    elif msg == 'удалить все группы для видео' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type='video_groups', event='clear all')
                    elif msg == 'удалить все группы для аудио' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type='audio_groups', event='clear all')
                    elif msg == 'удалить все группы для постов' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type='wall_groups', event='clear all')
                    elif msg == 'удалить все группы для пикч' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type='pic_groups', event='clear all')
                    elif msg == 'удалить все группы для зверьков' and admin_check(chat_id, user_id):
                        chat_info_update(chat_id, chat_info_type='cre_groups', event='clear all')
'''
