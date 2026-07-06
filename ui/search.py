import customtkinter as ctk


def create_search(parent):

    # ==========================
    # Search Frame
    # ==========================
    search_frame = ctk.CTkFrame(
        parent,
        corner_radius=10
    )

    search_frame.pack(
        fill="x",
        padx=20,
        pady=(10, 10)
    )

    # ==========================
    # Search Entry
    # ==========================
    search_entry = ctk.CTkEntry(
        search_frame,
        width=470,
        height=34,
        placeholder_text="🔍 Search German Word..."
    )

    search_entry.grid(
        row=0,
        column=0,
        padx=(10, 10),
        pady=10,
        sticky="w"
    )

    # ==========================
    # Search Button
    # ==========================
    search_btn = ctk.CTkButton(
        search_frame,
        text="Search",
        width=140,
        height=34
    )

    search_btn.grid(
        row=0,
        column=1,
        padx=(0, 10),
        pady=10,
        sticky="w"
    )

    # ===================================
    # Hidden Widgets (Compatibility Only)
    # ===================================

    clear_btn = ctk.CTkButton(
        search_frame,
        text=""
    )

    level_option = ctk.CTkOptionMenu(
        search_frame,
        values=["All"]
    )

    category_option = ctk.CTkOptionMenu(
        search_frame,
        values=["All"]
    )

    # Hide Widgets
    clear_btn.grid_remove()
    level_option.grid_remove()
    category_option.grid_remove()

    return (
        search_entry,
        search_btn,
        clear_btn,
        level_option,
     
        category_option
    )