import customtkinter as ctk


def create_sidebar(parent):

    sidebar = ctk.CTkFrame(
        parent,
        width=230,
        corner_radius=0
    )

    sidebar.pack(
        side="left",
        fill="y"
    )

    # -----------------------
    # Logo
    # -----------------------
    title = ctk.CTkLabel(
        sidebar,
        text="🇩🇪\nGerman\nVocabulary\nManager",
        font=("Segoe UI", 22, "bold"),
        justify="center"
    )

    title.pack(
        pady=(25, 35)
    )

    # -----------------------
    # Menu Buttons
    # -----------------------

    menu = [
        "🏠 Dashboard",
        "📚 All Words",
        "⭐ Favorites",
        "✅ Learned",
        "🃏 Flash Cards",
        "📝 Quiz Mode",
        "📊 Statistics",
        "🎯 Daily Goal",
        "📤 Export",
        "💾 Backup",
        "⚙ Settings",
        "ℹ About"
    ]

    buttons = []

    for item in menu:

        btn = ctk.CTkButton(
            sidebar,
            text=item,
            width=190,
            height=42,
            anchor="w",
            corner_radius=8
        )

        btn.pack(
            pady=5,
            padx=15
        )

        buttons.append(btn)

    # -----------------------
    # Footer
    # -----------------------

    version = ctk.CTkLabel(
        sidebar,
        text="Version 2.0",
        text_color="gray"
    )

    version.pack(
        side="bottom",
        pady=20
    )

    return (
        sidebar,
        buttons
    )