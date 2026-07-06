import customtkinter as ctk


def create_buttons(
    parent,
    save_command,
    update_command,
    delete_command,
    favorite_command,
    learned_command,
    export_command,
    clear_command
):

    # ===================================
    # Button Frame
    # ===================================
    button_frame = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    button_frame.pack(
        pady=(10, 20)
    )

    # ===================================
    # Save
    # ===================================
    save_btn = ctk.CTkButton(
        button_frame,
        text="💾 Save",
        width=120,
        height=36,
        command=save_command
    )

    save_btn.grid(
        row=0,
        column=0,
        padx=6,
        pady=5
    )

    # ===================================
    # Update
    # ===================================
    update_btn = ctk.CTkButton(
        button_frame,
        text="✏ Update",
        width=120,
        height=36,
        command=update_command
    )

    update_btn.grid(
        row=0,
        column=1,
        padx=6,
        pady=5
    )

    # ===================================
    # Delete
    # ===================================
    delete_btn = ctk.CTkButton(
        button_frame,
        text="🗑 Delete",
        width=120,
        height=36,
        fg_color="#D32F2F",
        hover_color="#B71C1C",
        command=delete_command
    )

    delete_btn.grid(
        row=0,
        column=2,
        padx=6,
        pady=5
    )

    # ===================================
    # Favorite
    # ===================================
    favorite_btn = ctk.CTkButton(
        button_frame,
        text="⭐ Favorite",
        width=120,
        height=36,
        fg_color="#F39C12",
        hover_color="#D68910",
        command=favorite_command
    )

    favorite_btn.grid(
        row=0,
        column=3,
        padx=6,
        pady=5
    )

    # ===================================
    # Export PDF
    # ===================================
    export_btn = ctk.CTkButton(
        button_frame,
        text="📄 Export PDF",
        width=130,
        height=36,
        fg_color="#1565C0",
        hover_color="#0D47A1",
        command=export_command
    )

    export_btn.grid(
        row=0,
        column=4,
        padx=6,
        pady=5
    )

    # ===================================
    # Clear
    # ===================================
    clear_btn = ctk.CTkButton(
        button_frame,
        text="🧹 Clear",
        width=120,
        height=36,
        command=clear_command
    )

    clear_btn.grid(
        row=0,
        column=5,
        padx=6,
        pady=5
    )

    # ===================================
    # Hidden Learned Button
    # ===================================
    learned_btn = ctk.CTkButton(
        button_frame,
        text=""
    )

    learned_btn.grid_remove()

    return (
        save_btn,
        update_btn,
        delete_btn,
        favorite_btn,
        learned_btn,
        export_btn,
        clear_btn
    )