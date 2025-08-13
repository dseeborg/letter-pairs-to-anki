# Letter Pairs to Anki
This project was designed to make the preparation for solving the 3x3 Rubik's cube blindfolded more approachable. It allows users to convert their letter pair words from a Google sheet into an Anki deck to memorize the words with respect to their corresponding letter pairs.

Using a [templated google sheet](https://docs.google.com/spreadsheets/d/1vwlLjfaebzXQog7uCI8SlPPk0EnjjC31DwllGXnep2g/edit?usp=sharing) (credit to [JPerm](https://www.youtube.com/@JPerm)), you can use a letter scheme of your choosing.
Simply replace the letters with the ones from your scheme.
Now you can begin brainstorming words for each letter pair. This sheet is meant for visual memorization of Old Pochmann (OP) corners.

If you do not use the template, your sheet will still work as long the structure of the cells is the same and the cells with words have a white cell color.
Only white cells are selected as letter pair words; words in other colored cells will be ignored.

## *Note*
This is very much a work in progress, meaning the setup isn't that user friendly. This is something I hope to improve in the near future.

## Requriements
Have Python and Pip installed.

After downloading this project, go into its directory via terminal and enter `pip install -r requirements.txt`.

You will also need a Google service account and a Google service account key file. See the instructions below for more information.

## Google Service Account
This video has steps for creating a Google service account and a private key for it: https://youtu.be/hyUw-koO2DA?t=21

After downloading the service account key file, place it somewhere you won't lose it such as in the this project's directory.

## Usage
In terminal, go to the project's directory and enter `python main.py`. You will be prompted by the command line interface and can
continue from there.