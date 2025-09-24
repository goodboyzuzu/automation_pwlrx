from customtkinter import CTkFrame, CTkLabel, CTkEntry, CTkButton, CTkTextbox, StringVar, END

class CTab(CTkFrame):
    def __init__(self, master=None):
        super().__init__(master)
        self.lot_id_var = StringVar()
        self._create_widgets()

    def _create_widgets(self):
        padding = {"padx": 10, "pady": 8}

        label = CTkLabel(self, text="Enter Lot ID:")
        label.grid(row=0, column=0, sticky="w", **padding)

        entry = CTkEntry(self, textvariable=self.lot_id_var)
        entry.grid(row=0, column=1, sticky="ew", **padding)

        search_btn = CTkButton(self, text="Search", command=self._on_search)
        search_btn.grid(row=0, column=2, sticky="ew", **padding)

        self.output_textbox = CTkTextbox(self, height=15)
        self.output_textbox.grid(row=1, column=0, columnspan=3, sticky="nsew", **padding)

        self.columnconfigure(1, weight=1)

    def _on_search(self):
        lot_id = self.lot_id_var.get().strip()
        if lot_id:
            results = self.search_files(lot_id)
            self.output_textbox.delete('1.0', END)
            self.output_textbox.insert(END, results)
        else:
            self.output_textbox.delete('1.0', END)
            self.output_textbox.insert(END, "Please enter a valid Lot ID.")

    def search_files(self, lot_id):
        # Placeholder for the actual search logic
        # This should call a function from src/utils/search.py
        return f"Searching for files starting with: {lot_id}"  # Replace with actual search results