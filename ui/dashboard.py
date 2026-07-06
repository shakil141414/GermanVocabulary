import customtkinter as ctk
from controllers.vocabulary_controller import VocabularyController


def create_dashboard(parent):

    # ==========================
    # Title
    # ==========================
    title = ctk.CTkLabel(
        parent,
        text="Dashboard",
        font=("Segoe UI", 20, "bold")
    )

    title.pack(
        anchor="w",
        padx=20,
        pady=(20, 40)
    )

    # ==========================
    # Total Words
    # ==========================
    total_frame = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    total_frame.pack(
        fill="x",
        padx=20,
        pady=10
    )

    ctk.CTkLabel(
        total_frame,
        text="📖 Total Words :",
        font=("Segoe UI", 15)
    ).pack(
        side="left"
    )

    total_label = ctk.CTkLabel(
        total_frame,
        text=str(VocabularyController.total_words()),
        font=("Segoe UI", 15, "bold")
    )

    total_label.pack(
        side="right"
    )

    # ==========================
    # Favorite
    # ==========================
    favorite_frame = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    favorite_frame.pack(
        fill="x",
        padx=20,
        pady=10
    )

    ctk.CTkLabel(
        favorite_frame,
        text="⭐ Favorites :",
        font=("Segoe UI", 15)
    ).pack(
        side="left"
    )

    favorite_label = ctk.CTkLabel(
        favorite_frame,
        text=str(VocabularyController.favorite_count()),
        font=("Segoe UI", 15, "bold")
    )

    favorite_label.pack(
        side="right"
    )

    # ==========================
    # Learned
    # ==========================
    learned_frame = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    learned_frame.pack(
        fill="x",
        padx=20,
        pady=10
    )

    ctk.CTkLabel(
        learned_frame,
        text="☑ Learned :",
        font=("Segoe UI", 15)
    ).pack(
        side="left"
    )

    ctk.CTkLabel(
        learned_frame,
        text="0",
        font=("Segoe UI", 15, "bold")
    ).pack(
        side="right"
    )

    return (
        total_label,
        favorite_label
    )