import random
import tkinter as tk
import sys, os
from tkinter import messagebox
from pathlib import Path

def app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).parent

def resource_path(rel: str) -> str:
    candidates = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(Path(meipass) / rel)
    candidates.append(app_dir() / rel)

    for p in candidates:
        if p.exists():
            return str(p)
    return str(app_dir() / rel)

def build_ui():
    root = tk.Tk()
    root.title("Dice Rolla")
    ico_path = resource_path("dice.ico")
    root.iconbitmap(ico_path)

    dice_var = tk.StringVar(value=0)
    dice = tk.Label(root, textvariable=dice_var)
    dice.pack(pady=(0,6))

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=8)

    def roll_dice(sides: int) -> int:
        if sides < 1:
            raise ValueError("sides must be at least >= 1")
        rand_num = random.randint(1, sides)
        return dice_var.set(rand_num)

    roll_btn = tk.Button(btn_frame, text="Roll The Dice", command=lambda: roll_dice(6))
    roll_btn.pack(fill="x", padx=6)

    root.minsize(200, 50)
    return root
if __name__ == "__main__":
    build_ui().mainloop()