from openpyxl import Workbook, load_workbook
from datetime import datetime
from pathlib import Path
import sys
import os


class ExcelService:

    # =====================================
    # File Path
    # =====================================

    if getattr(sys, "frozen", False):
        BASE_DIR = Path(sys.executable).parent
    else:
        BASE_DIR = Path(__file__).parent.parent

    DATA_DIR = BASE_DIR / "data"
    DATA_DIR.mkdir(exist_ok=True)

    FILE_PATH = DATA_DIR / "vocabulary.xlsx"

    # =====================================
    # Create Excel File
    # =====================================

    @classmethod
    def create_file(cls):

        if cls.FILE_PATH.exists():
            return

        workbook = Workbook()

        sheet = workbook.active
        sheet.title = "Vocabulary"

        sheet.append([
            "Serial",
            "German Word",
            "Bangla Meaning",
            "German Sentence",
            "Bangla Sentence",
            "Date",
            "Favorite"
        ])

        workbook.save(cls.FILE_PATH)
        workbook.close()

    # =====================================
    # Save Word
    # =====================================

    @classmethod
    def save_word(
        cls,
        german,
        bangla,
        german_sentence,
        bangla_sentence
    ):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)

        sheet = workbook.active

        serial = sheet.max_row

        today = datetime.now().strftime("%d-%m-%Y")

        sheet.append([
            serial,
            german,
            bangla,
            german_sentence,
            bangla_sentence,
            today,
            "No"
        ])

        workbook.save(cls.FILE_PATH)
        workbook.close()

    # =====================================
    # Total Words
    # =====================================

    @classmethod
    def get_total_words(cls):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)

        sheet = workbook.active

        total = sheet.max_row - 1

        workbook.close()

        return total
        # =====================================
    # Get All Words
    # =====================================

    @classmethod
    def get_all_words(cls):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)
        sheet = workbook.active

        data = []

        for row in sheet.iter_rows(min_row=2, values_only=True):
            data.append(list(row))

        workbook.close()

        return data

    # =====================================
    # Search Words
    # =====================================

    @classmethod
    def search_words(cls, keyword):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)
        sheet = workbook.active

        keyword = keyword.lower().strip()

        data = []

        for row in sheet.iter_rows(min_row=2, values_only=True):

            german = str(row[1]).lower()

            if keyword in german:
                data.append(list(row))

        workbook.close()

        return data

    # =====================================
    # Update Word
    # =====================================

    @classmethod
    def update_word(
        cls,
        row_number,
        german,
        bangla,
        german_sentence,
        bangla_sentence
    ):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)
        sheet = workbook.active

        sheet.cell(row=row_number, column=2).value = german
        sheet.cell(row=row_number, column=3).value = bangla
        sheet.cell(row=row_number, column=4).value = german_sentence
        sheet.cell(row=row_number, column=5).value = bangla_sentence

        workbook.save(cls.FILE_PATH)
        workbook.close()

    # =====================================
    # Delete Word
    # =====================================

    @classmethod
    def delete_word(cls, row_number):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)
        sheet = workbook.active

        sheet.delete_rows(row_number)

        workbook.save(cls.FILE_PATH)
        workbook.close()

    # =====================================
    # Favorite Toggle
    # =====================================

    @classmethod
    def favorite_word(cls, row_number):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)
        sheet = workbook.active

        value = sheet.cell(row=row_number, column=7).value

        if value == "Yes":
            sheet.cell(row=row_number, column=7).value = "No"
        else:
            sheet.cell(row=row_number, column=7).value = "Yes"

        workbook.save(cls.FILE_PATH)
        workbook.close()

    # =====================================
    # Favorite Count
    # =====================================

    @classmethod
    def favorite_count(cls):

        cls.create_file()

        workbook = load_workbook(cls.FILE_PATH)
        sheet = workbook.active

        total = 0

        for row in sheet.iter_rows(min_row=2):

            if row[6].value == "Yes":
                total += 1

        workbook.close()

        return total