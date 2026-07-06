from services.excel_service import ExcelService
from services.validator import is_empty, word_exists


class VocabularyController:

    @staticmethod
    def save(
        german,
        bangla,
        german_sentence,
        bangla_sentence
    ):

        if is_empty(
            german,
            bangla,
            german_sentence,
            bangla_sentence
        ):
            return False, "Please fill in all fields."

        if word_exists(german):
            return False, f'"{german}" already exists.'

        ExcelService.save_word(
            german,
            bangla,
            german_sentence,
            bangla_sentence
        )

        return True, "Word saved successfully!"

    @staticmethod
    def total_words():
        return ExcelService.get_total_words()

    @staticmethod
    def all_words():
        return ExcelService.get_all_words()

    @staticmethod
    def search(keyword):
        return ExcelService.search_words(keyword)

    @staticmethod
    def update(
        row_number,
        german,
        bangla,
        german_sentence,
        bangla_sentence
    ):

        ExcelService.update_word(
            row_number,
            german,
            bangla,
            german_sentence,
            bangla_sentence
        )

        return True, "Word updated successfully!"

    @staticmethod
    def delete(row_number):

        ExcelService.delete_word(row_number)

        return True, "Word deleted successfully!"

    # ==========================
    # Favorite
    # ==========================

    @staticmethod
    def favorite(row_number):

        ExcelService.favorite_word(row_number)

        return True, "Favorite updated successfully!"

    @staticmethod
    def favorite_count():

        return ExcelService.favorite_count()