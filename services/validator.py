from openpyxl import load_workbook
import os

FILE_PATH = "data/vocabulary.xlsx"


def is_empty(german, bangla, german_sentence, bangla_sentence):

    return (
        german == "" or
        bangla == "" or
        german_sentence == "" or
        bangla_sentence == ""
    )


def word_exists(german):

    if not os.path.exists(FILE_PATH):
        return False

    workbook = load_workbook(FILE_PATH)

    sheet = workbook.active

    for row in sheet.iter_rows(min_row=2):

        cell = row[1].value

        if cell is None:
            continue

        if str(cell).strip().lower() == german.strip().lower():

            workbook.close()
            return True

    workbook.close()

    return False