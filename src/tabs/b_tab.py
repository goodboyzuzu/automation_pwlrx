import customtkinter as ctk
from tkinter import scrolledtext
from utils.search import search_files  # Assuming this function is defined in search.py

class BTab(ctk.CTkFrame):
    def __init__(self, master=None):
        super().__init__(master)
        self._create_widgets()

    def _create_widgets(self):
        padding = {"padx": 10, "pady": 8}

        self.lot_id_label = ctk.CTkLabel(self, text="Enter Lot ID:")
        self.lot_id_label.grid(row=0, column=0, sticky="w", **padding)

        self.lot_id_var = ctk.StringVar()
        self.lot_id_entry = ctk.CTkEntry(self, textvariable=self.lot_id_var)
        self.lot_id_entry.grid(row=0, column=1, sticky="ew", **padding)
        self.lot_id_entry.focus()

        self.search_button = ctk.CTkButton(self, text="Search", command=self._on_search)
        self.search_button.grid(row=0, column=2, sticky="ew", **padding)

        self.output_text = scrolledtext.ScrolledText(self, wrap="word", height=15)
        self.output_text.grid(row=1, column=0, columnspan=3, sticky="nsew", **padding)

        self.columnconfigure(1, weight=1)

    def _on_search(self):
        lot_id = self.lot_id_var.get().strip()
        if lot_id:
            results = search_files(lot_id)  # This function should return a list of matching files
            self.output_text.delete(1.0, "end")  # Clear previous results
            if results:
                self.output_text.insert("end", "\n".join(results))
            else:
                self.output_text.insert("end", "No files found.")
        else:
            self.output_text.delete(1.0, "end")
            self.output_text.insert("end", "Please enter a valid Lot ID.")