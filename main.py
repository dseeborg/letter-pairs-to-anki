from sheet_parser import store_sheet_data, create_cards
from anki_builder import build_deck, package_deck
import os
from dotenv import load_dotenv, set_key
import tkinter as tk
from tkinter.filedialog import askopenfilename, askdirectory
import ctypes
import sys

ENV_FILE = '.env'
DEFAULT_SPREADSHEET_NAME = '3 BLD Letter Pairs'
DEFAULT_ORIGIN_ROW = 2
DEFAULT_ORIGIN_COL = 2
DEFAULT_DECK_NAME = '3 BLD Letter Pairs'
DEFAULT_PKG_FILE_NAME = 'output'

def set_dpi_awareness():
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except:
        pass

def defaulted_input(toEnter, default):
    user_input = input(f"Enter {toEnter}.\nPress enter again to default to '{default}': ")
    if user_input:
        return user_input
    return default

def key_file_input():
    key_file_path_input = input('Press enter to select your service account key file.' +
                                "\nOtherwise, enter your service account key's absolute path: ")
    if key_file_path_input:
        return key_file_path_input
    
    FILE_TYPE = 'json'
    FILE_EXT = '.' + FILE_TYPE
    FILE_TYPE_NAME = FILE_TYPE.upper() + ' files'
    FILE_WILD_CARD_PATTERN = '*' + FILE_TYPE
    DISPLAYED_FILE_TYPES = [(FILE_TYPE_NAME, FILE_WILD_CARD_PATTERN)]

    window = tk.Tk()
    window.wm_attributes('-topmost', 1)
    window.withdraw()
    key_file_path = askopenfilename(defaultextension = FILE_EXT, filetypes = DISPLAYED_FILE_TYPES)
    return key_file_path
    
def pkg_folder_input():
    pkg_folder_path_input = input('Press enter to select the folder where the anki package will be stored.' +
                                  "\nOtherwise, enter the folder's path: ")
    if pkg_folder_path_input:
        return pkg_folder_path_input
    
    pkg_folder_path = askdirectory()
    return pkg_folder_path

def ss_name_input():
    return defaulted_input('spreadsheet name', DEFAULT_SPREADSHEET_NAME)

def origin_row_input():
    return defaulted_input('origin row', DEFAULT_ORIGIN_ROW)

def origin_col_input():
    return defaulted_input('origin_col', DEFAULT_ORIGIN_COL)

def deck_name_input():
    return defaulted_input('deck name', DEFAULT_DECK_NAME)

def pkg_file_name_input():
    return defaulted_input('the desired file name for the anki package', DEFAULT_PKG_FILE_NAME)

def config_env():
    print('Configure setup...')

    with open(ENV_FILE, 'w') as f:
        pass

    for var, input_func in ENV_VARS_INPUT_FUNCS.items():
        val = input_func()
        set_key(ENV_FILE, var, str(val))

def check_env():
    if not os.path.exists(ENV_FILE):
        config_env()

def edit_env(var_to_edit):
    load_dotenv(override = True)

    var_curr_val = os.getenv(var_to_edit)
    print(f'\nCurrent: {var_curr_val}')

    var_new_val = ENV_VARS_INPUT_FUNCS[var_to_edit]()
    set_key(ENV_FILE, var_to_edit, var_new_val)
    
def lp_sheet_to_anki():
    load_dotenv(override = True)

    key_file_path = os.getenv(ENV_VARS[0])
    ss_name = os.getenv(ENV_VARS[1])
    origin_row = int(os.getenv(ENV_VARS[2]))
    origin_col = int(os.getenv(ENV_VARS[3]))
    deck_name = os.getenv(ENV_VARS[4])
    pkg_folder_location = os.getenv(ENV_VARS[5])
    pkg_file_name = os.getenv(ENV_VARS[6])

    sheet_data = store_sheet_data(key_file_path, ss_name, origin_row, origin_col)
    row_data, letters, letter_pairs = sheet_data
    cards = create_cards(row_data, letters, letter_pairs, origin_row, origin_col)
    deck = build_deck(cards, deck_name)
    package_deck(deck, pkg_folder_location, pkg_file_name)

def get_gen_or_edit_env_input():
    print('\nPress enter to generate the anki deck.' +
          '\nOtherwise, enter the respective number for the configuration setting you would like to edit.')
    for i, env_var in enumerate(ENV_VARS, start = 1):
        print(f'{i}: {env_var}')
    print(f'{len(ENV_VARS) + 1}: Reconfigure all settings')
    print(f'{len(ENV_VARS) + 2}: Exit')
    option = input('Enter here: ')

    if not option:
        return lp_sheet_to_anki

    if (option.isdigit()):
        option = int(option)
        if (1 <= option <= len(ENV_VARS)):
            return edit_env(ENV_VARS[option - 1])
        if (option == len(ENV_VARS) + 1):
            return config_env
        if (option == len(ENV_VARS) + 2):
            sys.exit(0)
    
    return None
    
def gen_or_edit_env():
    option_func = get_gen_or_edit_env_input()
    while option_func is None:
        option_func = get_gen_or_edit_env_input()
    option_func()

ENV_VARS_INPUT_FUNCS = {
    'SERVICE_ACCOUNT_KEY_FILE_PATH': key_file_input,
    'SPREADSHEET_NAME': ss_name_input,
    'ORIGIN_ROW': origin_row_input,
    'ORIGIN_COL': origin_col_input,
    'DECK_NAME': deck_name_input,
    'PKG_FOLDER_LOCATION': pkg_folder_input,
    'PKG_FILE_NAME': pkg_file_name_input
}
ENV_VARS = list(ENV_VARS_INPUT_FUNCS.keys())

def main():
    set_dpi_awareness()
    check_env()
    while True:
        gen_or_edit_env()

if __name__ == '__main__':
    main()