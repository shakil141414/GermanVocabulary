import customtkinter as ctk

from tkinter import filedialog, messagebox

from controllers.vocabulary_controller import VocabularyController
from services.pdf_service import PDFService


def open_export_window(parent):

    window = ctk.CTkToplevel(parent)

    window.title("Export Vocabulary")

    window.geometry("430x420")

    window.resizable(False, False)

    # ==========================
    # Title
    # ==========================

    title = ctk.CTkLabel(
        window,
        text="📄 Export PDF",
        font=("Segoe UI", 22, "bold")
    )

    title.pack(
        pady=(20, 20)
    )

    # ==========================
    # Export Type
    # ==========================

    export_type = ctk.StringVar(value="All Words")

    all_radio = ctk.CTkRadioButton(
        window,
        text="All Words",
        variable=export_type,
        value="All Words"
    )

    all_radio.pack(
        anchor="w",
        padx=30
    )

    range_radio = ctk.CTkRadioButton(
        window,
        text="Custom Range",
        variable=export_type,
        value="Range"
    )

    range_radio.pack(
        anchor="w",
        padx=30,
        pady=(5,15)
    )

    # ==========================
    # Range Frame
    # ==========================

    range_frame = ctk.CTkFrame(
        window,
        fg_color="transparent"
    )

    range_frame.pack()

    ctk.CTkLabel(
        range_frame,
        text="Start"
    ).grid(
        row=0,
        column=0,
        padx=10
    )

    from_entry = ctk.CTkEntry(
        range_frame,
        width=120
    )

    from_entry.grid(
        row=1,
        column=0,
        padx=10
    )

    ctk.CTkLabel(
        range_frame,
        text="End"
    ).grid(
        row=0,
        column=1,
        padx=10
    )

    to_entry = ctk.CTkEntry(
        range_frame,
        width=120
    )

    to_entry.grid(
        row=1,
        column=1,
        padx=10
    )

    # ==========================
    # Export Button
    # ==========================

    export_btn = ctk.CTkButton(
        window,
        text="📄 Download PDF",
        width=220,
        height=40
    )

    export_btn.pack(
        pady=35
    )
        # ===================================
    # Export Function
    # ===================================

    def export_pdf():

        rows = VocabularyController.all_words()

        file = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF File", "*.pdf")],
            initialfile="German_Vocabulary.pdf"
        )

        if not file:
            return

        try:

            # --------------------------
            # All Words
            # --------------------------
            if export_type.get() == "All Words":

                PDFService.export_all(
                    rows,
                    file
                )

            # --------------------------
            # Custom Range
            # --------------------------
            else:

                if (
                    from_entry.get().strip() == ""
                    or
                    to_entry.get().strip() == ""
                ):
                    messagebox.showwarning(
                        "Warning",
                        "Please enter Start and End number."
                    )
                    return

                start = int(from_entry.get())
                end = int(to_entry.get())

                if start > end:

                    messagebox.showwarning(
                        "Warning",
                        "Start number must be smaller than End number."
                    )

                    return

                PDFService.export_range(
                    rows,
                    start,
                    end,
                    file
                )

            messagebox.showinfo(
                "Success",
                "PDF Export Completed Successfully."
            )

            window.destroy()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ===================================
    # Button Command
    # ===================================

    export_btn.configure(
        command=export_pdf
    )

    # ===================================
    # Focus
    # ===================================

    from_entry.focus()

    window.grab_set()

    window.mainloop()