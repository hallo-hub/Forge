"""FORGE Launcher: Installieren, Starten, Testen, Prüfen, Aktualisieren, Bug melden."""
import os
import queue
import subprocess
import sys
import threading
import tkinter as tk
import webbrowser
from tkinter import messagebox

from launcher import core

BG, SIDE, FG, ACCENT = "#1f1f1f", "#181818", "#d4d4d4", "#a371f7"
FLAGS = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0


def button(parent, text, command):
    return tk.Button(parent, text=text, command=command, bg="#313131", fg=FG, relief="flat",
                     activebackground=ACCENT, activeforeground="white", font=("Segoe UI", 11),
                     padx=18, pady=8, cursor="hand2", bd=0, highlightthickness=0)


class Launcher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FORGE Launcher")
        self.geometry("820x540")
        self.configure(bg=BG)
        self.messages, self.busy = queue.Queue(), False
        side = tk.Frame(self, bg=SIDE, width=230)
        side.pack(side="left", fill="y")
        logo = tk.Canvas(side, width=190, height=130, bg=SIDE, highlightthickness=0)
        logo.create_polygon(95, 8, 137, 32, 137, 80, 95, 104, 53, 80, 53, 32, fill=ACCENT)
        logo.create_text(95, 56, text="F", fill="white", font=("Segoe UI", 34, "bold"))
        logo.create_text(95, 120, text="FORGE", fill="white", font=("Segoe UI", 14, "bold"))
        logo.pack(padx=20, pady=12)
        for text, command in [("▶  Starten", self.start), ("Installieren / Reparieren", self.install),
                              ("Testen", self.test), ("Dateien prüfen", self.check),
                              ("Aktualisieren", self.update_forge), ("Bug melden", self.report),
                              ("Lizenz", self.license)]:
            button(side, text, command).pack(fill="x", padx=12, pady=3)
        tk.Label(side, text=f"Version {core.version()}", bg=SIDE, fg="#777").pack(side="bottom", pady=8)
        self.log = tk.Text(self, bg=BG, fg=FG, relief="flat", font=("Consolas", 10), wrap="word", state="disabled", highlightthickness=0)
        self.log.pack(fill="both", expand=True, padx=14, pady=14)
        self.write("Willkommen. Beim ersten Mal auf „Installieren / Reparieren“ klicken.")
        self.after(100, self.poll)

    def write(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text.rstrip() + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def poll(self):
        while not self.messages.empty():
            self.write(self.messages.get())
        self.after(100, self.poll)

    def background(self, job):
        if self.busy:
            self.write("Bitte warten, es läuft bereits eine Aktion.")
            return
        self.busy = True

        def work():
            try:
                job()
            except Exception as error:
                self.messages.put(f"Fehler: {error}")
            finally:
                self.busy = False

        threading.Thread(target=work, daemon=True).start()

    def command(self, args):
        process = subprocess.Popen([str(a) for a in args], cwd=core.ROOT, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, text=True, errors="replace", creationflags=FLAGS)
        for line in process.stdout:
            self.messages.put(line)
        if process.wait():
            raise RuntimeError(f"Befehl fehlgeschlagen (Code {process.returncode})")

    def install(self):
        def job():
            if sys.version_info < (3, 10):
                raise RuntimeError("Python 3.10 oder neuer wird benötigt")
            python = sys.executable.replace("pythonw.exe", "python.exe")
            self.command([python, "-m", "venv", ".venv"])
            self.command([core.venv_python(), "-m", "pip", "install", "-r", "requirements-dev.txt"])
            self.messages.put("Installation fertig.")
        self.background(job)

    def installed(self):
        if core.venv_python().exists():
            return True
        self.write("Bitte zuerst installieren.")
        return False

    def start(self):
        if self.installed():
            subprocess.Popen([str(core.venv_python(windowed=True)), "-m", "forge"], cwd=core.ROOT)
            self.write("FORGE wird gestartet. Fehler stehen in forge.log (Debug Center).")

    def test(self):
        if self.installed():
            self.background(lambda: self.command([core.venv_python(), "-m", "pytest"]))

    def check(self):
        def job():
            problems = core.verify()
            self.messages.put("\n".join(problems) if problems else "Alle Dateien entsprechen dem Stand auf GitHub.")
        self.background(job)

    def update_forge(self):
        if messagebox.askyesno("Aktualisieren", "Eigene Änderungen an FORGE-Dateien werden überschrieben. Fortfahren?"):
            def job():
                core.update()
                self.messages.put("Aktualisiert. Launcher neu öffnen und „Installieren“ klicken.")
            self.background(job)

    def license(self):
        self.write((core.ROOT / "LICENSE").read_text(encoding="utf-8"))

    def report(self):
        window = tk.Toplevel(self, bg=BG)
        window.title("Bug melden")
        fields = {}
        for name in ["Titel *", "Beschreibung *", "Schritte zum Nachstellen *", "Erwartet / tatsächlich",
                     "Bereich und Schweregrad", "Log-Auszug (keine privaten Daten)"]:
            tk.Label(window, text=name, bg=BG, fg=FG).pack(anchor="w", padx=12, pady=(8, 0))
            box = tk.Text(window, width=70, height=1 if name == "Titel *" else 3, bg="#313131", fg=FG,
                          insertbackground=FG, relief="flat")
            box.pack(padx=12)
            fields[name] = box

        def send():
            values = {name: box.get("1.0", "end").strip() for name, box in fields.items()}
            if not all(value for name, value in values.items() if name.endswith("*")):
                messagebox.showwarning("Bug melden", "Bitte alle Felder mit * ausfüllen.", parent=window)
                return
            title = values.pop("Titel *")
            webbrowser.open(core.bug_url(title, values))
            window.destroy()

        tk.Label(window, text="Die Meldung ist auf GitHub öffentlich.", bg=BG, fg="#999").pack(pady=6)
        button(window, "Auf GitHub öffnen", send).pack(pady=(0, 12))


if __name__ == "__main__":
    Launcher().mainloop()
