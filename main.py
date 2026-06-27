import os
from func import *

if os.path.exists('user_config.json'):
    main_menu()
else:
    choose_language()