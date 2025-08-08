import genanki
import random

def build_deck(cards, deck_name):
    # generate model id and deck id
    MODEL_ID = random.randrange(1 << 30, 1 << 31)
    DECK_ID = random.randrange(1 << 30, 1 << 31)

    # creating model
    MODEL = genanki.Model(
        MODEL_ID,
        'Basic Model',
        fields = [
            {'name': 'Question'},
            {'name': 'Answer'},
        ],
        templates = [
            {
                'name': 'Basic Card',
                'qfmt': '{{Question}}',
                'afmt': '{{FrontSide}}<hr>{{Answer}}',
            },
        ],
        css = '''.card {
            font-family: arial;
            font-size: 20px;
            line-height: 1.5;
            text-align: center;
            color: black;
            background-color: white;
        }''')

    # creating deck
    deck = genanki.Deck(
        DECK_ID,
        deck_name)

    # adding cards to deck
    for card in cards:
        letter_pair = card[0]
        word = card[1]
        note = genanki.Note(
            model = MODEL,
            fields = [letter_pair, word])
        deck.add_note(note)
    return deck

def package_deck(deck, pkg_folder_location, pkg_file_name):
    PKG_FILE_EXTENSION = '.apkg'
    PKG_FILE_PATH = pkg_folder_location + '/' + pkg_file_name + PKG_FILE_EXTENSION
    genanki.Package(deck).write_to_file(PKG_FILE_PATH)