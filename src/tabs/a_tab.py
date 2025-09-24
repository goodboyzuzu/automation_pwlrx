import customtkinter as ctk
from tkinter import ttk
from utils.search import search_files, find_good_log_and_count

class ATab(ctk.CTkFrame):
    def __init__(self, master=None):
        super().__init__(master)
        self._create_widgets()

    def _create_widgets(self):
        padding = {"padx": 12, "pady": 8}

        # allow the frame's columns/rows to expand so children can resize/center
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)   # make the output row expandable
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3) # center column takes most space
        self.grid_columnconfigure(2, weight=1)

        self.lot_id_label = ctk.CTkLabel(self, text="Enter Lot ID:")
        # right-align the label so entry appears centered
        self.lot_id_label.grid(row=0, column=0, sticky="e", **padding)

        self.lot_id_var = ctk.StringVar()
        self.lot_id_entry = ctk.CTkEntry(self, textvariable=self.lot_id_var)
        # allow entry to expand horizontally
        self.lot_id_entry.grid(row=0, column=1, sticky="ew", **padding)
        self.lot_id_entry.focus()

        self.search_button = ctk.CTkButton(self, text="Search", command=self._on_search)
        # keep button near the right side of the top row
        self.search_button.grid(row=0, column=2, sticky="w", **padding)
        # replace the scrolled text with a treeview table (file path, count)
        self.table_container = ctk.CTkFrame(self)
        self.table_container.grid(row=1, column=0, columnspan=3, sticky="nsew", padx=12, pady=12)
        # allow the container to expand
        self.table_container.grid_rowconfigure(0, weight=1)
        self.table_container.grid_columnconfigure(0, weight=1)

        # Treeview to show results: two columns (file_path, count)
        self.output_table = ttk.Treeview(self.table_container, columns=("file_path", "count"), show="headings")
        self.output_table.heading("file_path", text="File Path")
        self.output_table.heading("count", text="Count")
        # make file_path expand, keep count narrow
        self.output_table.column("file_path", anchor="w")
        self.output_table.column("count", width=80, anchor="center")

        # vertical scrollbar
        vsb = ttk.Scrollbar(self.table_container, orient="vertical", command=self.output_table.yview)
        self.output_table.configure(yscrollcommand=vsb.set)

        self.output_table.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")

    def _on_search(self):
        lot_id = self.lot_id_var.get().strip()
        # clear previous table rows
        for iid in self.output_table.get_children():
            self.output_table.delete(iid)

        if lot_id:
            results = search_files(lot_id)  # This function should return a list of matching files
            if results:
                for path in results:
                    # try to resolve a SELECTED_BLK_COUNT line for this file/directory
                    selected_line = find_good_log_and_count(path)
                    display_count = selected_line if selected_line else ""
                    self.output_table.insert("", "end", values=(path, display_count))
            else:
                self.output_table.insert("", "end", values=("No files found.", ""))
        else:
            self.output_table.insert("", "end", values=("Please enter a valid Lot ID.", ""))