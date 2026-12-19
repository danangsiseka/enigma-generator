# Danang Siseka. 2026-12-19T06:56:04Z. Enigma Generator. English-language Tkinter desktop interface for reversible text ciphers. Python. Status: Complete

import tkinter as tk
from tkinter import messagebox, ttk

from ciphers import transform_text


# ===== APPLICATION CONFIGURATION =====
# Begin — APPLICATION CONFIGURATION
# Define the visual palette, typography, and supported cipher labels.
# Last Modified: 2026-12-19T06:56:04Z
APP_TITLE = "ENIGMA GENERATOR"
BACKGROUND = "#101522"
PANEL = "#192235"
FIELD = "#0D1422"
ACCENT = "#8B9CFF"
TEXT = "#EDF0FA"
MUTED = "#9AA6BC"
METHODS = {
    "Caesar Shift": "caesar",
    "Fibonacci Shift": "fibonacci",
    "Vigenere Cipher": "vigenere",
}


# End — APPLICATION CONFIGURATION

# ===== DESKTOP APPLICATION =====
# Begin — DESKTOP APPLICATION
# Build an accessible single-window workflow for encryption and decryption.
# Last Modified: 2026-12-19T06:56:04Z
class EnigmaGenerator:
    """Tkinter application for transforming text with classical ciphers."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("860x720")
        self.root.minsize(680, 600)
        self.root.configure(bg=BACKGROUND)

        self.method_var = tk.StringVar(value="Caesar Shift")
        self.key_var = tk.StringVar(value="3")
        self.mode_var = tk.StringVar(value="encrypt")
        self.status_var = tk.StringVar(value="Ready when you are.")

        self._configure_style()
        self._build_interface()
        self._update_key_state()

    def _configure_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground=FIELD, background=PANEL,
                        foreground=TEXT, arrowcolor=TEXT, padding=8)
        style.map("TCombobox", fieldbackground=[("readonly", FIELD)],
                  foreground=[("readonly", TEXT)])
        style.configure("TRadiobutton", background=PANEL, foreground=TEXT,
                        font=("Segoe UI", 10))
        style.map("TRadiobutton", background=[("active", PANEL)],
                  foreground=[("active", TEXT)])

    def _label(self, parent: tk.Widget, text: str, **kwargs: object) -> tk.Label:
        return tk.Label(parent, text=text, bg=PANEL, fg=TEXT,
                        font=("Segoe UI", 10, "bold"), **kwargs)

    def _build_interface(self) -> None:
        header = tk.Frame(self.root, bg=BACKGROUND)
        header.pack(fill="x", padx=34, pady=(28, 18))
        tk.Label(header, text="ENIGMA / TEXT LAB", bg=BACKGROUND, fg=ACCENT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(header, text="Turn plain text into the unknown.", bg=BACKGROUND,
                 fg=TEXT, font=("Segoe UI", 23, "bold")).pack(anchor="w", pady=(5, 3))
        tk.Label(header, text="A small playground for three classic cipher methods.",
                 bg=BACKGROUND, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w")

        panel = tk.Frame(self.root, bg=PANEL, highlightthickness=1,
                         highlightbackground="#29344B")
        panel.pack(fill="both", expand=True, padx=34, pady=(0, 14))

        controls = tk.Frame(panel, bg=PANEL)
        controls.pack(fill="x", padx=22, pady=(20, 12))
        self._label(controls, "CIPHER METHOD").grid(row=0, column=0, sticky="w")
        self.method_box = ttk.Combobox(controls, textvariable=self.method_var,
                                       values=list(METHODS), state="readonly", width=25)
        self.method_box.grid(row=1, column=0, sticky="ew", padx=(0, 16), pady=(7, 0))
        self.method_box.bind("<<ComboboxSelected>>", lambda _event: self._update_key_state())

        self.key_label = self._label(controls, "KEY / SHIFT")
        self.key_label.grid(row=0, column=1, sticky="w")
        self.key_entry = tk.Entry(controls, textvariable=self.key_var, bg=FIELD,
                                  fg=TEXT, insertbackground=TEXT, relief="flat",
                                  font=("Segoe UI", 10), width=22)
        self.key_entry.grid(row=1, column=1, sticky="ew", ipady=9, pady=(7, 0))
        controls.columnconfigure(0, weight=1)
        controls.columnconfigure(1, weight=1)

        mode_frame = tk.Frame(panel, bg=PANEL)
        mode_frame.pack(fill="x", padx=22, pady=(5, 12))
        self._label(mode_frame, "OPERATION").pack(side="left", padx=(0, 18))
        ttk.Radiobutton(mode_frame, text="Encrypt", variable=self.mode_var,
                        value="encrypt").pack(side="left", padx=(0, 15))
        ttk.Radiobutton(mode_frame, text="Decrypt", variable=self.mode_var,
                        value="decrypt").pack(side="left")

        self._label(panel, "YOUR TEXT").pack(anchor="w", padx=22, pady=(5, 7))
        self.input_box = self._text_area(panel, height=6)
        self.input_box.pack(fill="both", expand=True, padx=22)
        self.input_box.insert("1.0", "The truth is hidden in plain sight.")

        actions = tk.Frame(panel, bg=PANEL)
        actions.pack(fill="x", padx=22, pady=14)
        self._button(actions, "TRANSFORM TEXT", self._transform, primary=True).pack(side="left")
        self._button(actions, "CLEAR", self._clear).pack(side="left", padx=9)
        self._button(actions, "SWAP", self._swap).pack(side="left")

        self._label(panel, "RESULT").pack(anchor="w", padx=22, pady=(2, 7))
        self.output_box = self._text_area(panel, height=6)
        self.output_box.pack(fill="both", expand=True, padx=22, pady=(0, 8))
        self._button(panel, "COPY RESULT", self._copy).pack(anchor="e", padx=22, pady=(0, 15))

        footer = tk.Frame(self.root, bg=BACKGROUND)
        footer.pack(fill="x", padx=36, pady=(0, 16))
        tk.Label(footer, textvariable=self.status_var, bg=BACKGROUND, fg=MUTED,
                 font=("Segoe UI", 9)).pack(side="left")
        tk.Label(footer, text="LOCAL ONLY  •  NO DATA UPLOAD", bg=BACKGROUND,
                 fg=MUTED, font=("Segoe UI", 8, "bold")).pack(side="right")

    @staticmethod
    def _text_area(parent: tk.Widget, *, height: int) -> tk.Text:
        return tk.Text(parent, height=height, wrap="word", bg=FIELD, fg=TEXT,
                       insertbackground=TEXT, selectbackground="#46568A",
                       relief="flat", borderwidth=0, padx=12, pady=10,
                       font=("Consolas", 10), undo=True)

    @staticmethod
    def _button(parent: tk.Widget, label: str, command, *, primary: bool = False) -> tk.Button:
        background = ACCENT if primary else "#28344A"
        foreground = "#101522" if primary else TEXT
        return tk.Button(parent, text=label, command=command, bg=background,
                         fg=foreground, activebackground="#AAB5FF",
                         activeforeground="#101522", relief="flat", bd=0,
                         padx=15, pady=9, cursor="hand2",
                         font=("Segoe UI", 9, "bold"))

    def _update_key_state(self) -> None:
        method = METHODS[self.method_var.get()]
        enabled = method != "fibonacci"
        self.key_entry.configure(state="normal" if enabled else "disabled")
        self.key_label.configure(text="SHIFT (WHOLE NUMBER)" if method == "caesar"
                                 else "KEY (A-Z)" if method == "vigenere" else "KEY NOT REQUIRED")
        if method == "caesar" and not self.key_var.get():
            self.key_var.set("3")

    def _transform(self) -> None:
        source = self.input_box.get("1.0", "end-1c")
        method = METHODS[self.method_var.get()]
        try:
            result = transform_text(source, method, self.key_var.get(),
                                    decrypt=self.mode_var.get() == "decrypt")
        except (TypeError, ValueError) as error:
            messagebox.showerror("Cannot transform text", str(error), parent=self.root)
            self.status_var.set("Check the input and cipher key.")
            return
        self.output_box.delete("1.0", "end")
        self.output_box.insert("1.0", result)
        self.status_var.set("Text transformed successfully.")

    def _clear(self) -> None:
        self.input_box.delete("1.0", "end")
        self.output_box.delete("1.0", "end")
        self.status_var.set("Workspace cleared.")

    def _swap(self) -> None:
        result = self.output_box.get("1.0", "end-1c")
        if not result:
            self.status_var.set("There is no result to swap.")
            return
        self.input_box.delete("1.0", "end")
        self.input_box.insert("1.0", result)
        self.output_box.delete("1.0", "end")
        self.mode_var.set("decrypt" if self.mode_var.get() == "encrypt" else "encrypt")
        self.status_var.set("Result moved to input; operation switched.")

    def _copy(self) -> None:
        result = self.output_box.get("1.0", "end-1c")
        if not result:
            self.status_var.set("There is no result to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.status_var.set("Result copied to clipboard.")


# End — DESKTOP APPLICATION

# ===== APPLICATION ENTRY POINT =====
# Begin — APPLICATION ENTRY POINT
# Start the desktop interface when this module is executed directly.
# Last Modified: 2026-12-19T06:56:04Z
def main() -> None:
    root = tk.Tk()
    EnigmaGenerator(root)
    root.mainloop()


if __name__ == "__main__":
    main()


# End — APPLICATION ENTRY POINT
# ----- Technical Notes -----
# Requires Python 3.10+ and Tk support; no third-party packages are required.
# Cipher output is reversible obfuscation, not secure encryption.
# Code Link: Not yet published
# Developed by Danang Siseka
