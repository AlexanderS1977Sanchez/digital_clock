import tkinter as tk
from datetime import datetime


class DigitalClockApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Digital Clock")
        self.root.geometry("420x180")
        self.root.resizable(False, False)

        # Fondo
        self.root.configure(bg="#111111")

        # Label principal (hora)
        self.time_label = tk.Label(
            self.root,
            text="00:00:00",
            font=("Consolas", 48, "bold"),
            fg="#00ff88",
            bg="#111111"
        )
        self.time_label.pack(pady=(25, 0))

        # Label secundario (fecha)
        self.date_label = tk.Label(
            self.root,
            text="Monday, 01 Jan 2000",
            font=("Consolas", 14),
            fg="#ffffff",
            bg="#111111"
        )
        self.date_label.pack(pady=(10, 0))

        self.update_clock()

    def update_clock(self):
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%A, %d %b %Y")

        self.time_label.config(text=current_time)
        self.date_label.config(text=current_date)

        # Actualiza cada 1000 ms (1 segundo)
        self.root.after(1000, self.update_clock)

    def run(self):
        self.root.mainloop()