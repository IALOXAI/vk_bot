import vk_api
from random import randint, choice
import config
import requests, hashlib, urllib, random, string, re

vk_session = vk_api.VkApi(config.my_account['login'], config.my_account['password'])
print('Залогинились')
vk_session.auth()
session_api = vk_session.get_api()


def find_picture(groups_dict, amount, random):
    group = choice(list(groups_dict))
    try:
        max_num_dict = {}
        buffer = []
        print('ищем картинку')
        if random == 0:
            if 'count' in groups_dict[group]:
                max_num = groups_dict[group]['count']
            else:
                max_num = session_api.photos.get(owner_id=group, album_id='wall', count=0, offset=groups_dict[group]['offset'])['count']
                max_num_dict[group] = max_num

            photos = session_api.photos.get(owner_id=group, album_id='wall', count=amount, offset=randint(groups_dict[group]['offset'], max_num))['items']
            for element in photos:
                buffer.append('photo' + str(group) + '_' + str(element['id']))  # adds an element to list
            attachment = ','.join(buffer)
        elif random == 1:
            if 'count' in groups_dict[group]:
                max_num = groups_dict[group]['count']
            else:
                max_num = session_api.photos.get(owner_id=group, album_id='wall', count=0, offset=groups_dict[group]['offset'])['count']
                max_num_dict[group] = max_num

            for i in range(amount):
                photo = session_api.photos.get(owner_id=group, album_id='wall', count=1, offset=randint(groups_dict[group]['offset'], max_num))['items'][0]
                buffer.append('photo' + str(group) + '_' + str(photo['id']))
            attachment = ','.join(buffer)
        else:
            for i in range(amount):
                group = choice(list(groups_dict))

                if 'count' in groups_dict[group]:
                    max_num = groups_dict[group]['count']
                else:
                    max_num = session_api.photos.get(owner_id=group, album_id='wall', count=0, offset=groups_dict[group]['offset'])['count']
                    max_num_dict[group] = max_num

                photo = session_api.photos.get(owner_id=group, album_id='wall', count=1, offset=randint(groups_dict[group]['offset'], max_num))['items'][0]
                buffer.append('photo' + str(group) + '_' + str(photo['id']))
            attachment = ','.join(buffer)
        return attachment, group, max_num_dict
    except:
        attachment = 'photo166367882_457255304'
        return attachment, group, {}


def find_video(groups_dict, amount, random):  # list, int, bool
    group = choice(list(groups_dict))
    try:
        buffer = []
        max_num_dict = {}
        print('ищем видео')
        if random == 0:
            if 'count' in groups_dict[group]:
                max_num = groups_dict[group]['count']
            else:
                max_num = session_api.video.get(owner_id=group, album_id=-2, count=0, offset=groups_dict[group]['offset'])['count']
                max_num_dict[group] = max_num

            videos = session_api.video.get(owner_id=group, album_id=-2, count=amount, offset=randint(groups_dict[group]['offset'], max_num))['items']
            for element in videos:
                buffer.append('video' + str(group) + '_' + str(element['id']))  # adds an element to list
            attachment = ','.join(buffer)
        elif random == 1:
            if 'count' in groups_dict[group]:
                max_num = groups_dict[group]['count']
            else:
                max_num = session_api.video.get(owner_id=group, album_id=-2, count=0, offset=groups_dict[group]['offset'])['count']
                max_num_dict[group] = max_num

            for i in range(amount):
                video = session_api.video.get(owner_id=group, album_id=-2, count=1, offset=randint(groups_dict[group]['offset'], max_num))['items'][0]
                buffer.append('video' + str(group) + '_' + str(video['id']))
            attachment = ','.join(buffer)
        else:
            for i in range(amount):
                group = choice(list(groups_dict))

                if 'count' in groups_dict[group]:
                    max_num = groups_dict[group]['count']
                else:
                    max_num = session_api.video.get(owner_id=group, album_id=-2, count=0, offset=groups_dict[group]['offset'])['count']
                    max_num_dict[group] = max_num

                video = session_api.video.get(owner_id=group, album_id=-2, count=1, offset=randint(groups_dict[group]['offset'], max_num))['items'][0]
                buffer.append('video' + str(group) + '_' + str(video['id']))
            attachment = ','.join(buffer)
        return attachment, group, max_num_dict
    except:
        attachment = 'photo166367882_457255304'
        return attachment, group, {}


def find_creature(groups_dict):
    group = choice(list(groups_dict))
    try:
        print('ищем жабку')
        max_num = session_api.photos.get(owner_id=group, album_id='wall', count=0, offset=groups_dict[group]['offset'])['count']
        photo = session_api.photos.get(owner_id=group, album_id='wall', count=1, offset=randint(groups_dict[group]['offset'], max_num))['items']
        attachment = 'photo' + str(group) + '_' + str(photo[0]['id'])
        return attachment, group
    except:
        attachment = '0'
        return attachment, group


class VkAndroidApi(object):
    session = requests.Session()
    session.headers = {"User-Agent": "VKAndroidApp/4.13.1-1206 (Android 4.4.3; SDK 19; armeabi; ; ru)", "Accept": "image/gif, image/x-xbitmap, image/jpeg, image/pjpeg, */*"}

    def __init__(this, login=None, password=None, token=None, secret=None, v=5.95):
        this.v = v;
        this.device_id = "".join(random.choice(string.ascii_lowercase+string.digits) for i in range(16))

        if token is not None and secret is not None:
            this.token = token
            this.secret = secret
            return
        # Генерируем рандомный device_id
        answer = this.session.get(
            "https://oauth.vk.com/token?grant_type=password&scope=nohttps,audio&client_id=2274003&client_secret=hHbZxrka2uZ6jB1inYsH&username={login}&password={password}".format(
                login=login, password=password), headers={'User-Agent': 'Mozilla/4.0 (compatible; ICS)'}).json()
        if "error" in answer:
            raise PermissionError("invalid login|password!")
        this.secret = answer["secret"]
        this.token = answer["access_token"]
        # Методы, "Открывающие" доступ к аудио. Без них, аудио получить не получится
        this.method('execute.getUserInfo', func_v=9),
        this._send('/method/auth.refreshToken?access_token={token}&v={v}&device_id={device_id}&lang=ru'.format(token=this.token, v=v, device_id=this.device_id))

    def method(this, method, **params):
        url = ("/method/{method}?v={v}&access_token={token}&device_id={device_id}".format(method=method, v=this.v, token=this.token, device_id=this.device_id)
               + "".join("&%s=%s" % (i, params[i]) for i in params if params[i] is not None))
        # генерация ссылки по которой будет генерироваться md5-подпись
        # в даннаой ссылке нет urlencode параметров
        return this._send(url, params, method);

    def _send(this, url, params=None, method=None, headers=None):
        hash = hashlib.md5((url+this.secret).encode()).hexdigest()
        if method is not None and params is not None:
            url = ("/method/{method}?v={v}&access_token={token}&device_id={device_id}".format(method=method, token=this.token, device_id=this.device_id, v=this.v)
                   + "".join(
                "&"+i+"="+urllib.parse.quote_plus(str(params[i])) for i in params if(params[i] is not None)
                ))
        if headers is None:
            return this.session.get('https://api.vk.com'+url+"&sig="+hash).json()
        else:
            return this.session.get('https://api.vk.com'+url+"&sig="+hash, headers=headers).json()
    _pattern = re.compile(r'/[a-zA-Z\d]{6,}(/.*?[a-zA-Z\d]+?)/index.m3u8()')

    def to_mp3(self, url):
        return self._pattern.sub(r'\1\2.mp3', url)


vk = VkAndroidApi(login=config.my_account['login'], password=config.my_account['password'])


def find_audio(groups_dict, amount, random):  # list, int, bool
    group = choice(list(groups_dict))
    try:
        buffer = []
        max_num_dict = {}
        print('ищем аудио')
        if random == 0:
            if 'count' in groups_dict[group]:
                max_num = groups_dict[group]['count']
            else:
                max_num = vk.method("audio.get", owner_id=group, count=0, offset=groups_dict[group]['offset'])['response']['count']
                max_num_dict[group] = max_num

            audios = vk.method("audio.get", owner_id=group, count=amount, offset=randint(groups_dict[group]['offset'], max_num))['response']['items']
            for element in audios:
                buffer.append('audio' + str(group) + '_' + str(element['id']))  # adds an element to list
            attachment = ','.join(buffer)
        elif random == 1:
            if 'count' in groups_dict[group]:
                max_num = groups_dict[group]['count']
            else:
                max_num = vk.method("audio.get", owner_id=group, count=0, offset=groups_dict[group]['offset'])['response']['count']
                max_num_dict[group] = max_num

            for i in range(amount):
                audio = vk.method("audio.get", owner_id=group, count=amount, offset=randint(groups_dict[group]['offset'], max_num))['response']['items'][0]
                buffer.append('audio' + str(group) + '_' + str(audio['id']))
            attachment = ','.join(buffer)
        else:
            for i in range(amount):
                group = choice(list(groups_dict))

                if 'count' in groups_dict[group]:
                    max_num = groups_dict[group]['count']
                else:
                    max_num = vk.method("audio.get", owner_id=group, count=0, offset=groups_dict[group]['offset'])['response']['count']
                    max_num_dict[group] = max_num

                audio = vk.method("audio.get", owner_id=group, count=amount, offset=randint(groups_dict[group]['offset'], max_num))['response']['items'][0]
                buffer.append('audio' + str(group) + '_' + str(audio['id']))
            attachment = ','.join(buffer)
        return attachment, group, max_num_dict
    except:
        attachment = 'photo166367882_457255304'
        return attachment, group, {}


def find_wall(groups_dict):  # list, int, bool
    group = choice(list(groups_dict))
    try:
        max_num_dict = {}
        print('ищем пост')
        if 'count' in groups_dict[group]:
            max_num = groups_dict[group]['count']
        else:
            max_num = session_api.wall.get(owner_id=group, count=0, offset=groups_dict[group]['offset'])['count']
            max_num_dict[group] = max_num

        post = session_api.wall.get(owner_id=group, count=1, offset=randint(groups_dict[group]['offset'], max_num))['items']
        attachment = 'wall' + str(group) + '_' + str(post[0]['id'])
        print(max_num_dict)
        return attachment, group, max_num_dict
    except:
        attachment = 'photo166367882_457255304'
        return attachment, group, {}


def find_group(group_name):
    return session_api.groups.search(q=group_name, sort=0, count=1)['items'][0]


'''
    except FloatingPointError:
        return find_creature(groups)


def save_picture(session_api, picture_url):



def album_update(session_api, which_album):



# 271006972 жека, 271006958 гачик, 270787292 цитаты, 270513504 мемы, 278869491 сглыпа


vk = VkAndroidApi(login=config.my_account['login'], password=config.my_account['password'])  # или token="token",secret="secret"
secret, token = vk.secret, vk.token
audios, playlists = vk.method("execute", code="return [API.audio.get({count:2}),API.audio.getPlaylists({count:1,owner_id:API.users.get()[0].id})];")['response']
# или
audio = vk.method("audio.get", owner_id=100)['response']
'''
