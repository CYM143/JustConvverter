import os, json
from config import BOLD, RESET, UNDERLINE
from localisation import localisation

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
        print('path exists')