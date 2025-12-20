from app.tasks import toggle_heading, toggle_heading_mode, toggle_anchor_mode, add_anchor
from app.driver import get_driver
from app.config import TASK_LIST_URL
import tkinter as tk
import keyboard

class Gui:
    def __init__(self, root):
        self.root = root
        self.root.title("EQS Copilot")
        self.driver = None
        self.mode = "none"
        self.btns = {}

        self.label = tk.Label(root, text="Hello, World!")
        self.label.pack(pady=10)

        start_btn = tk.Button(root, text="Start", command=self.open_task_list)
        start_btn.pack(pady=5)

        for heading in [1, 2, 3]:
            heading_btn = tk.Button(root, text=f"H{heading}", command=lambda h=heading: self.toggle_heading_mode(h))
            heading_btn.pack(pady=2)
            self.btns[heading] = heading_btn

        anchor_btn = tk.Button(root, text="Anchor", command=lambda: self.toggle_anchor_mode())
        anchor_btn.pack(pady=2)
        self.btns["Anchor"] = anchor_btn

        # Keyboard shortcuts
        keyboard.add_hotkey('ctrl+shift+1', lambda: self.toggle_heading_mode("H1"))
        keyboard.add_hotkey('ctrl+q', lambda: self.toggle_heading("H1"))

    def open_task_list(self):
        self.driver = get_driver()
        self.driver.get(TASK_LIST_URL)

    def toggle_heading(self, heading):
        if self.driver:
            toggle_heading(self.driver, heading)

    def toggle_heading_mode(self, heading):
        if self.driver:
            toggle_heading_mode(self.driver, heading)
            self.mode = heading
            for h, btn in self.btns.items():
                btn.config(relief="sunken" if h == heading else "raised")

    def toggle_anchor_mode(self):
        if self.driver:
            toggle_anchor_mode(self.driver)
            self.mode = "Anchor"
            for h, btn in self.btns.items():
                btn.config(relief="sunken" if h == "Anchor" else "raised")
