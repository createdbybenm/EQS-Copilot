from gui.main_window import Gui
# from updater.updater import check_for_updates
import tkinter as tk

if __name__ == "__main__":
    # optional: check for updates
    # check_for_updates()

    root = tk.Tk()
    app = Gui(root)
    root.mainloop()
