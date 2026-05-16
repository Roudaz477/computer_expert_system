import customtkinter as ctk

from rules import ComputerExpert
from facts import ComputerProblem
from config import *


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class ExpertSystemGUI:

    def __init__(self):

        self.app = ctk.CTk()
        self.app.title(APP_TITLE)
        self.app.geometry(WINDOW_SIZE)

        self.build_ui()

        self.app.mainloop()

    def build_ui(self):

        # =========================
        # TITLE
        # =========================

        title = ctk.CTkLabel(
            self.app,
            text="💻 SMART COMPUTER EXPERT SYSTEM 💻",
            font=FONT_TITLE
        )

        title.pack(pady=20)

        # =========================
        # MAIN FRAME
        # =========================

        self.frame = ctk.CTkFrame(
            self.app,
            fg_color=FRAME_COLOR
        )

        self.frame.pack(
            padx=20,
            pady=10,
            fill="both",
            expand=True
        )

        # =========================
        # CHECKBOXES
        # =========================

        self.symptoms = {}

        symptom_list = [
            ("Computer does not power on", "power_no"),
            ("Black screen", "black_screen"),
            ("Beep sound", "beep_sound"),
            ("Fan is working", "fan_working"),
            ("Overheating", "overheating"),
            ("Slow performance", "slow_performance"),
            ("Strange hard disk noises", "strange_noise"),
            ("Boot error", "boot_error"),
            ("Fan noise", "fan_noise")
        ]

        subtitle = ctk.CTkLabel(
            self.frame,
            text="Select Computer Symptoms",
            font=("Arial", 20, "bold")
        )

        subtitle.pack(pady=15)

        for text, key in symptom_list:

            checkbox = ctk.CTkCheckBox(
                self.frame,
                text=text,
                font=FONT_TEXT
            )

            checkbox.pack(anchor="w", padx=30, pady=8)

            self.symptoms[key] = checkbox

        # =========================
        # BUTTONS
        # =========================

        button_frame = ctk.CTkFrame(
            self.frame,
            fg_color="transparent"
        )

        button_frame.pack(pady=20)

        diagnose_btn = ctk.CTkButton(
            button_frame,
            text="🔍 Diagnose",
            command=self.run_diagnosis,
            fg_color=BUTTON_BLUE,
            width=180,
            height=45
        )

        diagnose_btn.grid(row=0, column=0, padx=10)

        clear_btn = ctk.CTkButton(
            button_frame,
            text="🗑 Clear",
            command=self.clear_all,
            fg_color="gray",
            width=180,
            height=45
        )

        clear_btn.grid(row=0, column=1, padx=10)

        exit_btn = ctk.CTkButton(
            button_frame,
            text="❌ Exit",
            command=self.app.destroy,
            fg_color=BUTTON_RED,
            width=180,
            height=45
        )

        exit_btn.grid(row=0, column=2, padx=10)

        # =========================
        # RESULT BOX
        # =========================

        self.result_box = ctk.CTkTextbox(
            self.frame,
            width=800,
            height=300,
            font=FONT_RESULT
        )

        self.result_box.pack(pady=20)

        self.result_box.insert("end", "🖥 SYSTEM READY...\n")

    # =========================
    # CLEAR
    # =========================

    def clear_all(self):

        for checkbox in self.symptoms.values():
            checkbox.deselect()

        self.result_box.delete("1.0", "end")

    # =========================
    # DISPLAY RESULT
    # =========================

    def show_result(self, message):

        self.result_box.delete("1.0", "end")

        self.result_box.insert("end", message)

    # =========================
    # RUN DIAGNOSIS
    # =========================

    def run_diagnosis(self):

        engine = ComputerExpert(
            result_callback=self.show_result
        )

        engine.reset()

        # =========================
        # DECLARE FACTS
        # =========================

        if self.symptoms["power_no"].get():
            engine.declare(
                ComputerProblem(power="no")
            )

        else:
            engine.declare(
                ComputerProblem(power="yes")
            )

        if self.symptoms["black_screen"].get():
            engine.declare(
                ComputerProblem(black_screen="yes")
            )

        if self.symptoms["beep_sound"].get():
            engine.declare(
                ComputerProblem(beep_sound="yes")
            )

        if self.symptoms["fan_working"].get():
            engine.declare(
                ComputerProblem(fan_working="yes")
            )

        if self.symptoms["overheating"].get():
            engine.declare(
                ComputerProblem(overheating="yes")
            )

        if self.symptoms["slow_performance"].get():
            engine.declare(
                ComputerProblem(slow_performance="yes")
            )

        if self.symptoms["strange_noise"].get():
            engine.declare(
                ComputerProblem(strange_noise="yes")
            )

        if self.symptoms["boot_error"].get():
            engine.declare(
                ComputerProblem(boot_error="yes")
            )

        if self.symptoms["fan_noise"].get():
            engine.declare(
                ComputerProblem(fan_noise="yes")
            )

        engine.run()


def launch_gui():
    ExpertSystemGUI()