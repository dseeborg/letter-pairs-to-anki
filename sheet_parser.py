import gspread
from gspread_formatting import color
import io
import sys
from oauth2client.service_account import ServiceAccountCredentials

# cell color with text to store (white)
VAL_COLOR = color(red=1, green=1, blue=1)
# row/column indexing setup for access cells (1-indexed on sheet)
NUM_MEMO_LETTERS = 24

# dict color to named tuple color
def to_color(dict_color):
    return color(red=dict_color.get('red', 0),
                 green=dict_color.get('green', 0),
                 blue=dict_color.get('blue', 0))

def store_sheet_data(key_file_path, spreadsheet_name, origin_row, origin_col):
    # setup
    SCOPES = [
        'https://www.googleapis.com/auth/spreadsheets.readonly',
        'https://www.googleapis.com/auth/drive.readonly'
    ]

    CREDS = ServiceAccountCredentials.from_json_keyfile_name(key_file_path, scopes=SCOPES)
    CLIENT = gspread.authorize(CREDS)

    SPREADSHEET = CLIENT.open(spreadsheet_name)
    WORKSHEET = SPREADSHEET.sheet1

    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

    # setup to access cell formatting (0-indexed on sheet, 0-indexed from sheet locally)
    METADATA = WORKSHEET.spreadsheet.fetch_sheet_metadata({
        'fields': 'sheets(data.rowData.values.effectiveFormat)',
    })
                                            # \/ why is the value of 'data' even a list lel (there is only one element in the list)
    SHEET_METADATA = METADATA['sheets'][0]['data'][0]
    ROW_DATA = SHEET_METADATA['rowData']

    # setup to access cell values (1-indexed on sheet, 0-indexed locally)
    DATA = WORKSHEET.range(origin_row - 1, origin_col,
                        origin_row + NUM_MEMO_LETTERS - 1, origin_col + NUM_MEMO_LETTERS - 1)
    LETTERS = DATA[:24]
    LETTER_PAIRS = DATA[24:]
    return (ROW_DATA, LETTERS, LETTER_PAIRS)

def create_cards(row_data, letters, letter_pairs, origin_row, origin_col):
    letters
    letter_pairs
    # looping through stored cells (0-indexed locally)
    cards = []
    row = 0
    col = 0
    for cell in letter_pairs:
        cell_format = row_data[origin_row + row - 1].get('values', [])[origin_col + col - 1].get('effectiveFormat', {})
        cell_bg_dict_color = cell_format['backgroundColor']
        cell_bg_color = to_color(cell_bg_dict_color)

        if (cell_bg_color == VAL_COLOR):
            letter1 = letters[row].value
            letter2 = letters[col].value
            letter_pair = letter1 + ' ' + letter2
            word = cell.value
            cards.append((letter_pair, word))

        col += 1
        if col == NUM_MEMO_LETTERS:
            col = 0
            row += 1
    return cards