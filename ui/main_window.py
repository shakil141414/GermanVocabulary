import customtkinter as ctk

from controllers.vocabulary_controller import VocabularyController

from ui.dialogs import (
    show_success,
    show_error,
    show_warning
)

from ui.dashboard import create_dashboard
from ui.search import create_search
from ui.form import create_form
from ui.buttons import create_buttons
from ui.table import create_table, update_table
from ui.export_window import open_export_window


def run_app():

    # =====================================
    # App Settings
    # =====================================

    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()

    app.title("German Vocabulary Manager")
    app.geometry("1400x820")
    app.minsize(1200,700)

    app.grid_columnconfigure(0, weight=0)
    app.grid_columnconfigure(1, weight=1)
    app.grid_rowconfigure(0, weight=1)

    # =====================================
    # Left Panel
    # =====================================

    left_frame = ctk.CTkFrame(
        app,
        width=220,
        corner_radius=12
    )

    left_frame.grid(
        row=0,
        column=0,
        padx=(10,5),
        pady=10,
        sticky="ns"
    )

    left_frame.grid_propagate(False)

    # =====================================
    # Right Panel
    # =====================================

    right_frame = ctk.CTkFrame(
        app,
        corner_radius=12
    )

    right_frame.grid(
        row=0,
        column=1,
        padx=(5,10),
        pady=10,
        sticky="nsew"
    )

    # =====================================
    # Dashboard
    # =====================================

    total_label, favorite_label = create_dashboard(
        left_frame
    )

    # =====================================
    # Search
    # =====================================

    (
        search_entry,
        search_btn,
        clear_search_btn,
        level_option,
        category_option
    ) = create_search(
        right_frame
    )

    # =====================================
    # Form
    # =====================================

    (
        german_entry,
        bangla_entry,
        sentence_entry,
        bangla_sentence_entry
    ) = create_form(
        right_frame
    )

    selected_item = None
        # =====================================
    # Refresh UI
    # =====================================

    def refresh_ui():

        update_table(
            table,
            VocabularyController.all_words()
        )

        total_label.configure(
            text=str(
                VocabularyController.total_words()
            )
        )

        favorite_label.configure(
            text=str(
                VocabularyController.favorite_count()
            )
        )

    # =====================================
    # Row Select
    # =====================================

    def row_clicked(event):

        nonlocal selected_item

        selected_item = table.focus()

        if not selected_item:
            return

        values = table.item(
            selected_item,
            "values"
        )

        german_entry.delete(0, "end")
        bangla_entry.delete(0, "end")
        sentence_entry.delete(0, "end")
        bangla_sentence_entry.delete(0, "end")

        german_entry.insert(0, values[1])
        bangla_entry.insert(0, values[2])
        sentence_entry.insert(0, values[3])
        bangla_sentence_entry.insert(0, values[4])

    # =====================================
    # Search
    # =====================================

    def search_data():

        keyword = search_entry.get().strip()

        if keyword == "":
            rows = VocabularyController.all_words()
        else:
            rows = VocabularyController.search(keyword)

        update_table(
            table,
            rows
        )

    def live_search(event):
        search_data()

    # =====================================
    # Clear
    # =====================================

    def clear_data():

        nonlocal selected_item

        german_entry.delete(0, "end")
        bangla_entry.delete(0, "end")
        sentence_entry.delete(0, "end")
        bangla_sentence_entry.delete(0, "end")

        selected_item = None

        try:
            table.selection_remove(
                table.selection()
            )
        except:
            pass

        german_entry.focus()

    # =====================================
    # Export
    # =====================================

    def export_data():
        open_export_window(app)

    # =====================================
    # Learned
    # =====================================

    def learned_data():
        show_success(
            "Learned feature coming soon..."
        )

    # =====================================
    # Save
    # =====================================

    def save_data():

        german = german_entry.get().strip()
        bangla = bangla_entry.get().strip()
        german_sentence = sentence_entry.get().strip()
        bangla_sentence = bangla_sentence_entry.get().strip()

        if (
            not german
            or not bangla
            or not german_sentence
            or not bangla_sentence
        ):
            show_warning(
                "Please fill in all fields."
            )
            return

        success, message = VocabularyController.save(
            german,
            bangla,
            german_sentence,
            bangla_sentence
        )

        if success:

            show_success(message)

            clear_data()
            refresh_ui()

        else:

            if "already exists" in message.lower():
                show_warning(message)
            else:
                show_error(message)
                    # =====================================
    # Update
    # =====================================

    def update_data():

        nonlocal selected_item

        if selected_item is None:
            show_warning("Please select a word first.")
            return

        values = table.item(selected_item, "values")
        row_number = int(values[0]) + 1

        success, message = VocabularyController.update(
            row_number,
            german_entry.get().strip(),
            bangla_entry.get().strip(),
            sentence_entry.get().strip(),
            bangla_sentence_entry.get().strip()
        )

        if success:
            show_success(message)
            clear_data()
            refresh_ui()
        else:
            show_error(message)

    # =====================================
    # Delete
    # =====================================

    def delete_data():

        nonlocal selected_item

        if selected_item is None:
            show_warning("Please select a word first.")
            return

        values = table.item(selected_item, "values")
        row_number = int(values[0]) + 1

        success, message = VocabularyController.delete(
            row_number
        )

        if success:
            show_success(message)
            clear_data()
            refresh_ui()
        else:
            show_error(message)

    # =====================================
    # Favorite
    # =====================================

    def favorite_data():

        nonlocal selected_item

        if selected_item is None:
            show_warning("Please select a word first.")
            return

        values = table.item(selected_item, "values")
        row_number = int(values[0]) + 1

        success, message = VocabularyController.favorite(
            row_number
        )

        if success:
            show_success(message)
            clear_data()
            refresh_ui()
        else:
            show_error(message)

    # =====================================
    # Buttons
    # =====================================

    (
        save_btn,
        update_btn,
        delete_btn,
        favorite_btn,
        learned_btn,
        export_btn,
        clear_btn
    ) = create_buttons(
        right_frame,
        save_data,
        update_data,
        delete_data,
        favorite_data,
        learned_data,
        export_data,
        clear_data
    )

    # =====================================
    # Table
    # =====================================

    table = create_table(
        right_frame
    )
        # =====================================
    # Search Button
    # =====================================

    search_btn.configure(
        command=search_data
    )

    search_entry.bind(
        "<KeyRelease>",
        live_search
    )

    # =====================================
    # Clear Search
    # =====================================

    def clear_search():

        search_entry.delete(0, "end")

        try:
            level_option.set("All")
            category_option.set("All")
        except:
            pass

        refresh_ui()

    clear_search_btn.configure(
        command=clear_search
    )

    # =====================================
    # Table Event
    # =====================================

    table.bind(
        "<<TreeviewSelect>>",
        row_clicked
    )

    # =====================================
    # Status Bar
    # =====================================

    status = ctk.CTkLabel(
        app,
        text="Status : Ready",
        anchor="w",
        height=28
    )

    status.grid(
        row=1,
        column=0,
        columnspan=2,
        sticky="ew",
        padx=10,
        pady=(0, 8)
    )

    # =====================================
    # First Load
    # =====================================

    refresh_ui()

    # =====================================
    # Start App
    # =====================================

    app.mainloop()