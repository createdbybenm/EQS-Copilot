from app import driver
from app.tasks import toggle_heading, switch_heading_mode, switch_anchor_mode, add_anchor, reset_mode
from app.driver import get_driver, wait_for_start
from app.config import TASK_LIST_URL
from app.utils import load_config
import tkinter as tk
import keyboard

class Gui:
    def __init__(self, root, state):
        self.root = root
        self.state = state
        self.root.title("EQS Copilot")
        self.driver = None
        self.btns = {}

        self.label = tk.Label(root, text="Hello, World!")
        self.label.pack(pady=10)

        start_btn = tk.Button(root, text="Start", command=self.open_task_list)
        start_btn.pack(pady=5)

        for heading in [1, 2, 3]:
            heading_btn = tk.Button(root, text=f"H{heading}", command=lambda h=heading: self.toggle_heading_mode(h))
            heading_btn.pack(pady=2)
            self.btns[f"H{heading}"] = heading_btn

        anchor_btn = tk.Button(root, text="Anchor", command=lambda: self.toggle_anchor_mode())
        anchor_btn.pack(pady=2)
        self.btns["Anchor"] = anchor_btn

        # Keyboard shortcuts
        config = load_config()
        for h in [1, 2, 3]:
            set_key = config.get(f"set_h{h}", f"alt+{h}")
            mode_key = config.get(f"mode_h{h}", f"ctrl+alt+{h}")
            keyboard.add_hotkey(set_key, lambda h=h: self.toggle_heading(h))
            keyboard.add_hotkey(mode_key, lambda h=h: self.toggle_heading_mode(h))
        set_anchor_key = config.get("set_anchor", "alt+a")
        mode_anchor_key = config.get("mode_anchor", "ctrl+alt+a")
        keyboard.add_hotkey(set_anchor_key, lambda: add_anchor(self.driver) if self.driver else None)
        keyboard.add_hotkey(mode_anchor_key, lambda: self.toggle_anchor_mode())
        select_key = config.get("select_mode", "alt+s")
        keyboard.add_hotkey(select_key, lambda: self.reset_mode())

    def open_task_list(self):
        self.driver = get_driver()
        self.driver.get(TASK_LIST_URL)
        print("✅Navigated to task list.")
        if self.driver:
            wait_for_start(self.driver)
        

    def toggle_heading(self, heading):
        if self.driver:
            toggle_heading(self.driver, heading)

    def toggle_heading_mode(self, heading):
        if self.toggle_mode(f"H{heading}") and self.driver: switch_heading_mode(self.driver, heading)
            # self.mode = heading
            # for h, btn in self.btns.items():
            #     btn.config(relief="sunken" if h == heading else "raised")

    def toggle_anchor_mode(self):
        if self.toggle_mode("Anchor") and self.driver: switch_anchor_mode(self.driver)
            # self.mode = "Anchor"
            # for h, btn in self.btns.items():
            #     btn.config(relief="sunken" if h == "Anchor" else "raised")

    def toggle_mode(self, mode):
        if self.state.mode == mode:
            self.state.mode = None
            self.btns[mode].config(relief="raised")
            reset_mode(self.driver)
            return False
        else:
            self.state.mode = mode
            for m, btn in self.btns.items():
                btn.config(relief="sunken" if m == mode else "raised")
            return True
        
    def reset_mode(self):
        if self.toggle_mode(None) and self.driver: reset_mode(self.driver)


