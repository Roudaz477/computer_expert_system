from experta import *
from facts import ComputerProblem


class ComputerExpert(KnowledgeEngine):

    def __init__(self, result_callback=None):
        super().__init__()
        self.result_callback = result_callback

    def send_result(self, message):
        if self.result_callback:
            self.result_callback(message)

    # =========================
    # POWER PROBLEMS
    # =========================

    @Rule(ComputerProblem(power="no"))
    def power_problem(self):
        self.send_result(
            "⚡ POWER ISSUE DETECTED\n\n"
            "Diagnosis:\n"
            "- Power supply problem\n"
            "- Battery failure\n"
            "- Disconnected power cable\n\n"
            "Recommendation:\n"
            "• Check power cable\n"
            "• Test another charger\n"
            "• Replace power supply"
        )

    # =========================
    # RAM ISSUE
    # =========================

    @Rule(
        ComputerProblem(power="yes"),
        ComputerProblem(black_screen="yes"),
        ComputerProblem(beep_sound="yes")
    )
    def ram_problem(self):
        self.send_result(
            "🧠 RAM ISSUE DETECTED\n\n"
            "Diagnosis:\n"
            "- RAM not properly connected\n"
            "- RAM damaged\n\n"
            "Recommendation:\n"
            "• Remove and clean RAM\n"
            "• Try another RAM slot\n"
            "• Replace RAM"
        )

    # =========================
    # SCREEN ISSUE
    # =========================

    @Rule(
        ComputerProblem(power="yes"),
        ComputerProblem(black_screen="yes"),
        ComputerProblem(fan_working="yes")
    )
    def display_problem(self):
        self.send_result(
            "🖥 DISPLAY ISSUE DETECTED\n\n"
            "Diagnosis:\n"
            "- Screen problem\n"
            "- GPU issue\n\n"
            "Recommendation:\n"
            "• Test external monitor\n"
            "• Check display cable\n"
            "• Update graphics drivers"
        )

    # =========================
    # OVERHEATING
    # =========================

    @Rule(
        ComputerProblem(overheating="yes")
    )
    def overheating_problem(self):
        self.send_result(
            "🌡 OVERHEATING DETECTED\n\n"
            "Diagnosis:\n"
            "- Cooling issue\n"
            "- Dust accumulation\n\n"
            "Recommendation:\n"
            "• Clean cooling fan\n"
            "• Replace thermal paste\n"
            "• Improve ventilation"
        )

    # =========================
    # HARD DISK ISSUE
    # =========================

    @Rule(
        ComputerProblem(strange_noise="yes")
    )
    def hard_disk_problem(self):
        self.send_result(
            "💽 HARD DISK ISSUE DETECTED\n\n"
            "Diagnosis:\n"
            "- Hard disk failure possible\n\n"
            "Recommendation:\n"
            "• Backup your data immediately\n"
            "• Replace hard disk"
        )

    # =========================
    # VIRUS / SLOW SYSTEM
    # =========================

    @Rule(
        ComputerProblem(slow_performance="yes")
    )
    def virus_problem(self):
        self.send_result(
            "🦠 PERFORMANCE ISSUE DETECTED\n\n"
            "Diagnosis:\n"
            "- Possible virus\n"
            "- Low storage\n"
            "- Too many background apps\n\n"
            "Recommendation:\n"
            "• Scan with antivirus\n"
            "• Free disk space\n"
            "• Disable unnecessary startup apps"
        )

    # =========================
    # OS BOOT ISSUE
    # =========================

    @Rule(
        ComputerProblem(boot_error="yes")
    )
    def boot_problem(self):
        self.send_result(
            "⚠ BOOT ERROR DETECTED\n\n"
            "Diagnosis:\n"
            "- Operating system corruption\n\n"
            "Recommendation:\n"
            "• Repair operating system\n"
            "• Boot in safe mode\n"
            "• Reinstall Windows/Linux"
        )

    # =========================
    # FAN ISSUE
    # =========================

    @Rule(
        ComputerProblem(fan_noise="yes")
    )
    def fan_problem(self):
        self.send_result(
            "🌀 FAN ISSUE DETECTED\n\n"
            "Diagnosis:\n"
            "- Cooling fan problem\n\n"
            "Recommendation:\n"
            "• Clean fan dust\n"
            "• Replace fan if damaged"
        )