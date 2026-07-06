from tkinter import ttk
from controllers.vocabulary_controller import VocabularyController


def create_table(parent):

    style = ttk.Style()

    style.theme_use("default")

    style.configure(
        "Treeview",
        rowheight=34,
        font=("Segoe UI", 10),
        borderwidth=0
    )

    style.configure(
        "Treeview.Heading",
        font=("Segoe UI", 11, "bold")
    )

    columns = (
        "No",
        "German",
        "Bangla",
        "German Sentence",
        "Bangla Sentence",
        "Date"
    )

    table = ttk.Treeview(
        parent,
        columns=columns,
        show="headings",
        height=14
    )

    widths = {
        "No": 60,
        "German": 170,
        "Bangla": 170,
        "German Sentence": 280,
        "Bangla Sentence": 280,
        "Date": 110
    }

    for col in columns:

        table.heading(col, text=col)

        table.column(
            col,
            width=widths[col],
            anchor="center"
        )

    for row in VocabularyController.all_words():

        table.insert(
            "",
            "end",
            values=(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5]
            )
        )

    scrollbar = ttk.Scrollbar(
        parent,
        orient="vertical",
        command=table.yview
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(10, 20)
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    return table


def update_table(table, rows):

    table.delete(*table.get_children())

    for row in rows:

        table.insert(
            "",
            "end",
            values=(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5]
            )
        )