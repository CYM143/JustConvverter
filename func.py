import os, json
from config import *
from localisation import localisation
from format_settings.audio import convert_audio
from format_settings.photo import convert_photo
from format_settings.video import convert_video

def load_language():
    with open('user_config.json', 'r') as f:
        return json.load(f)['language']

def choose_language(): # Выбор языка
    os.system('cls' if os.name == 'nt' else 'clear')
    lang = input('Choose language for usage / Выберите язык для использования\n\n1 - English\n2 - Русский\n> ')
    
    while lang not in ['1', '2']:
        os.system('cls' if os.name == 'nt' else 'clear')
        lang = input('Please, put a correct number ! / Пожалуйста, введите корректный номер !\n\n1 - English\n2 - Русский\n> ')

    lang = "ru" if int(lang) == 2 else "en"
    cfd = {"language": lang}
    with open('user_config.json', 'w', encoding='utf-8') as f:
        json.dump(cfd, f, indent=4)
    
    main_menu()

def main_menu(): # Главное меню с выбором файлов
    os.system('cls' if os.name == 'nt' else 'clear')
    lang = load_language()

    print(f"{BOLD}Just Convverter{RESET}")
    print(localisation[lang]["main_menu"])

    choose = input("> ").strip()

    while choose != 'lang' and not os.path.exists(choose):
        choose = input(localisation[lang]["err_choose_main_menu"]).strip()

    if choose == 'lang':
        choose_language()
        return
    
    else:
        send_file_to_convert(choose)

def enter_path_menu(): # Ввод пути если формат в (send_file_to_convert) не поддерживется
    lang = load_language()
    path = input('> ')

    while not os.path.exists(path):
        path = input(localisation[lang]['err_to_find_path'])
    send_file_to_convert(path)

def send_file_to_convert(path: str): # Распределение по форматам и отправка на конвертацию
    file_format = path.split('.')[-1]
    lang = load_language()
    
    if file_format in video_formats:
        convert_video(path)
        return
    elif file_format in audio_formats:
        convert_audio(path)
        return
    elif file_format in photo_phormats:
        convert_photo(path)
        return
    else:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(localisation[lang]['err_format'])
        enter_path_menu()
        return