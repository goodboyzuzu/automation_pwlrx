# ...existing code...
import customtkinter as ctk
from tkinter import ttk
from tabs.a_tab import ATab
# from tabs.b_tab import BTab
# from tabs.c_tab import CTab

class App(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Tkinter CTk App")
        self.geometry("600x400")
        self.resizable(True, True)
        ctk.set_appearance_mode("Light")
        ctk.set_default_color_theme("blue")
        self._create_tabs()

    def _create_tabs(self) -> None:
        tabview = ctk.CTkTabview(self)
        tabview.pack(fill="both", expand=True)

        # create tabs with the same names you will reference below
        tabview.add("a")
        tabview.add("b")
        tabview.add("c")

        # get the container frame for each tab and place your custom frames inside
        container_a = tabview.tab("a")
        tab_a = ATab(container_a)
        tab_a.pack(fill="both", expand=True)

        container_b = tabview.tab("b")
        # tab_b = BTab(container_b)
        # tab_b.pack(fill="both", expand=True)

        container_c = tabview.tab("c")
        # tab_c = CTab(container_c)
        # tab_c.pack(fill="both", expand=True)

    def run(self) -> None:
        self.mainloop()

def main() -> None:
    app = App()
    app.run()

if __name__ == "__main__":
    main()
# ...existing code...