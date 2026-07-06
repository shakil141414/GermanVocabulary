import customtkinter as ctk


def create_form(parent):

    form_frame = ctk.CTkFrame(
        parent,
        corner_radius=12
    )

    form_frame.pack(
        fill="x",
        padx=20,
        pady=(10, 10)
    )

    # ==========================
    # Configure Grid
    # ==========================
    form_frame.grid_columnconfigure(1, weight=1)

    # ==========================
    # Title
    # ==========================
    title = ctk.CTkLabel(
        form_frame,
        text="Add New Word",
        font=("Segoe UI", 24, "bold")
    )

    title.grid(
        row=0,
        column=0,
        columnspan=2,
        pady=(15, 20)
    )

    labels = [
        "German Word",
        "Bangla Meaning",
        "German Sentence",
        "Bangla Sentence"
    ]

    placeholders = [
        "Enter German Word...",
        "বাংলা অর্থ লিখুন...",
        "Enter German Sentence...",
        "বাংলা বাক্য লিখুন..."
    ]

    entries = []

    for i in range(4):

        label = ctk.CTkLabel(
            form_frame,
            text=labels[i],
            font=("Segoe UI", 15, "bold")
        )

        label.grid(
            row=i + 1,
            column=0,
            padx=(20, 10),
            pady=8,
            sticky="w"
        )

        entry = ctk.CTkEntry(
            form_frame,
            height=40,
            placeholder_text=placeholders[i]
        )

        entry.grid(
            row=i + 1,
            column=1,
            padx=(0, 20),
            pady=8,
            sticky="ew"
        )

        entries.append(entry)

    return (
        entries[0],
        entries[1],
        entries[2],
        entries[3]
    )