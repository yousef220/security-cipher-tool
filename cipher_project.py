"""
Security of Information Systems - Course Project (Option 1)
Encryption & Decryption Application

Algorithms implemented
----------------------
1) Affine cipher (lecture 4)
       E(x) = (a * x + b) mod 26
       D(y) = a^-1 * (y - b) mod 26
   The key is the pair (a, b).  "a" must be coprime with 26, otherwise the
   cipher cannot be reversed, so the program refuses it.

2) Vigenere cipher (lecture 5)
       E(x) = (x + k) mod 26
       D(y) = (y - k) mod 26
   The key is a word.  Each letter of the word is a Caesar shift, and the
   word repeats until the message ends.

Both ciphers work on the English alphabet A-Z, keep the case of the letters,
and leave every other character (spaces, digits, punctuation) unchanged.

Requirements: Python 3.8 or newer, standard library only (tkinter).
Run:          python cipher_project.py
"""

import math
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

# --------------------------------------------------------------------------
# Constants
# --------------------------------------------------------------------------
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
MOD = 26
# Every value of "a" that has an inverse modulo 26 (gcd(a, 26) == 1).
VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]

BG = "#eef2f6"
CARD = "#ffffff"
BORDER = "#d5dde5"
NAVY = "#0f2a44"
ACCENT = "#1f6feb"
ACCENT_DARK = "#1a5fd0"
TEXT = "#1b2733"
MUTED = "#5b6b7c"
OK = "#1a7f37"
ERR = "#b42318"


class CipherError(ValueError):
    """Raised when the text or the key entered by the user is not valid."""


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
def is_letter(ch):
    """True only for the 26 English letters (upper or lower case)."""
    return ch.isascii() and ch.isalpha()


def shift_letter(ch, shift):
    """Move one English letter by `shift` positions, keeping its case."""
    base = ord("A") if ch.isupper() else ord("a")
    return chr((ord(ch) - base + shift) % MOD + base)


def letter_index(ch):
    """'A' -> 0, 'B' -> 1, ... 'Z' -> 25."""
    return ord(ch.upper()) - ord("A")


def mod_inverse(a, m=MOD):
    """Return the number x such that (a * x) mod m == 1."""
    a %= m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise CipherError(
        "a = %d has no inverse modulo %d, so the cipher cannot be reversed." % (a, m)
    )


# --------------------------------------------------------------------------
# Key validation
# --------------------------------------------------------------------------
def validate_affine_key(a_text, b_text):
    """Check the Affine key (a, b) and return it as two integers."""
    a_text = str(a_text).strip()
    b_text = str(b_text).strip()

    if not a_text and not b_text:
        raise CipherError("The key is empty. Enter a value for 'a' and for 'b'.")
    if not a_text:
        raise CipherError("The value of 'a' is empty.")
    if not b_text:
        raise CipherError("The value of 'b' is empty.")

    try:
        a = int(a_text)
    except ValueError:
        raise CipherError("'a' must be a whole number. You entered: %s" % a_text)

    try:
        b = int(b_text)
    except ValueError:
        raise CipherError("'b' must be a whole number. You entered: %s" % b_text)

    if not (0 <= a <= 25):
        raise CipherError("'a' must be between 0 and 25. You entered: %d" % a)
    if not (0 <= b <= 25):
        raise CipherError("'b' must be between 0 and 25. You entered: %d" % b)

    if math.gcd(a % MOD, MOD) != 1:
        raise CipherError(
            "a = %d is not allowed because it shares a factor with 26, "
            "so decryption would be impossible.\n\n"
            "Valid values for a: %s"
            % (a, ", ".join(str(v) for v in VALID_A))
        )

    return a, b


def validate_vigenere_key(key_text):
    """Check the Vigenere keyword and return it in upper case."""
    key = str(key_text).strip()

    if not key:
        raise CipherError("The keyword is empty. Enter a word such as LEMON.")

    for ch in key:
        if ch == " ":
            raise CipherError(
                "The keyword must not contain spaces.\n"
                "Use a single word, for example LEMON."
            )
        if not is_letter(ch):
            raise CipherError(
                "The keyword must contain English letters only.\n"
                "The character '%s' is not allowed." % ch
            )

    return key.upper()


# --------------------------------------------------------------------------
# Affine cipher
# --------------------------------------------------------------------------
def affine_encrypt(text, a, b):
    """Encrypt `text` with the Affine cipher: C = (a * P + b) mod 26."""
    a %= MOD
    result = []
    for ch in text:
        if is_letter(ch):
            x = letter_index(ch)
            result.append(shift_letter(ch, (a * x + b) - x))
        else:
            result.append(ch)
    return "".join(result)


def affine_decrypt(text, a, b):
    """Decrypt `text` with the Affine cipher: P = a^-1 * (C - b) mod 26."""
    a %= MOD
    inverse = mod_inverse(a)
    result = []
    for ch in text:
        if is_letter(ch):
            y = letter_index(ch)
            x = (inverse * (y - b)) % MOD
            result.append(shift_letter(ch, x - y))
        else:
            result.append(ch)
    return "".join(result)


# --------------------------------------------------------------------------
# Vigenere cipher
# --------------------------------------------------------------------------
def _vigenere(text, key, decrypt=False):
    """Shared implementation of the Vigenere cipher."""
    key = str(key).upper()
    if not key:
        raise CipherError("The keyword is empty. Enter a word such as LEMON.")
    shifts = [letter_index(ch) for ch in key]
    result = []
    i = 0  # position inside the key, advanced only on letters
    for ch in text:
        if is_letter(ch):
            shift = shifts[i % len(shifts)]
            if decrypt:
                shift = -shift
            result.append(shift_letter(ch, shift))
            i += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_encrypt(text, key):
    """Encrypt `text` with the Vigenere cipher."""
    return _vigenere(text, key, decrypt=False)


def vigenere_decrypt(text, key):
    """Decrypt `text` with the Vigenere cipher."""
    return _vigenere(text, key, decrypt=True)


# --------------------------------------------------------------------------
# Command line check (used by test_ciphers.py)
# --------------------------------------------------------------------------
def encrypt(algo, text, key):
    """Encrypt `text` with the chosen algorithm and a raw key.

    `key` is a tuple (a, b) for Affine and a string for Vigenere.
    """
    if algo == "affine":
        a, b = validate_affine_key(key[0], key[1])
        if not text.strip():
            raise CipherError("The text is empty.")
        return affine_encrypt(text, a, b)
    if algo == "vigenere":
        k = validate_vigenere_key(key)
        if not text.strip():
            raise CipherError("The text is empty.")
        return vigenere_encrypt(text, k)
    raise CipherError("Unknown algorithm: %s" % algo)


def decrypt(algo, text, key):
    """Decrypt `text` with the chosen algorithm and a raw key."""
    if algo == "affine":
        a, b = validate_affine_key(key[0], key[1])
        if not text.strip():
            raise CipherError("The text is empty.")
        return affine_decrypt(text, a, b)
    if algo == "vigenere":
        k = validate_vigenere_key(key)
        if not text.strip():
            raise CipherError("The text is empty.")
        return vigenere_decrypt(text, k)
    raise CipherError("Unknown algorithm: %s" % algo)


# --------------------------------------------------------------------------
# Graphical interface
# --------------------------------------------------------------------------
class CipherApp(tk.Tk):
    """Main window of the application."""

    AFFINE_INFO = (
        "Affine cipher:  C = (a * P + b) mod 26\n"
        "Key = two numbers (a, b).  'a' must be coprime with 26 "
        "(1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25), 'b' is 0 - 25."
    )
    VIGENERE_INFO = (
        "Vigenere cipher:  C = (P + K) mod 26\n"
        "Key = one word of English letters (for example LEMON). "
        "The word repeats along the message."
    )

    def __init__(self):
        super().__init__()
        self.title("Encryption & Decryption Tool  |  Affine and Vigenere")
        self.configure(bg=BG)
        self.minsize(940, 760)

        self.f_body = self._font(("Segoe UI", "Calibri", "DejaVu Sans"), 10)
        self.f_small = self._font(("Segoe UI", "Calibri", "DejaVu Sans"), 9)
        self.f_bold = self._font(("Segoe UI", "Calibri", "DejaVu Sans"), 10, "bold")
        self.f_title = self._font(("Segoe UI Semibold", "Segoe UI", "DejaVu Sans"), 19, "bold")
        self.f_sub = self._font(("Segoe UI", "Calibri", "DejaVu Sans"), 10)
        self.f_mono = self._font(("Consolas", "Courier New", "DejaVu Sans Mono"), 10)

        self.algo = tk.StringVar(value="affine")
        self.status = tk.StringVar(value="Ready. Choose an algorithm, enter the text and the key.")
        self.counter = tk.StringVar(value="0 characters")

        self._build_style()
        self._build_ui()
        self._on_algo_change()
        self._center_window()

        self.bind("<Control-Return>", lambda e: self.on_encrypt())
        self.bind("<Control-d>", lambda e: self.on_decrypt())

    # -- helpers ----------------------------------------------------------
    def _font(self, families, size, weight="normal"):
        available = set(tkfont.families(self))
        for name in families:
            if name in available:
                return (name, size, weight)
        return ("TkDefaultFont", size, weight)

    def _build_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background=BG)
        style.configure("Card.TFrame", background=CARD)
        style.configure("TLabel", background=BG, foreground=TEXT, font=self.f_body)
        style.configure("Card.TLabel", background=CARD, foreground=TEXT, font=self.f_body)
        style.configure("Muted.TLabel", background=CARD, foreground=MUTED, font=self.f_small)
        style.configure("Head.TLabel", background=CARD, foreground=NAVY, font=self.f_bold)
        style.configure("TRadiobutton", background=CARD, foreground=TEXT, font=self.f_body)
        style.map("TRadiobutton", background=[("active", CARD)])
        style.configure("TEntry", fieldbackground="#ffffff", padding=6)

    def _card(self, parent, title, row, column=0, columnspan=1, sticky="nsew"):
        """White rounded-looking box with a small heading."""
        outer = tk.Frame(parent, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        outer.grid(row=row, column=column, columnspan=columnspan, sticky=sticky, pady=(0, 10))
        inner = tk.Frame(outer, bg=CARD)
        inner.pack(fill="both", expand=True, padx=14, pady=12)
        tk.Label(inner, text=title, bg=CARD, fg=NAVY, font=self.f_bold).pack(anchor="w")
        return inner

    # -- interface --------------------------------------------------------
    def _build_ui(self):
        header = tk.Frame(self, bg=NAVY)
        header.pack(fill="x")
        tk.Label(
            header, text="Encryption & Decryption Tool", bg=NAVY, fg="#ffffff",
            font=self.f_title, anchor="w",
        ).pack(fill="x", padx=18, pady=(14, 0))
        tk.Label(
            header, text="Security of Information Systems  |  Course Project - Option 1  "
                         "|  Affine and Vigenere ciphers",
            bg=NAVY, fg="#b9cbe0", font=self.f_sub, anchor="w",
        ).pack(fill="x", padx=18, pady=(2, 14))

        body = ttk.Frame(self, padding=(14, 12, 14, 8))
        body.pack(fill="both", expand=True)
        body.columnconfigure(0, weight=1)
        body.rowconfigure(2, weight=3)
        body.rowconfigure(4, weight=2)

        # 1. algorithm -----------------------------------------------------
        card = self._card(body, "1.  Algorithm", row=0)
        row = tk.Frame(card, bg=CARD)
        row.pack(fill="x", pady=(6, 0))
        ttk.Radiobutton(
            row, text="Affine cipher", value="affine", variable=self.algo,
            command=self._on_algo_change,
        ).pack(side="left", padx=(0, 24))
        ttk.Radiobutton(
            row, text="Vigenere cipher", value="vigenere", variable=self.algo,
            command=self._on_algo_change,
        ).pack(side="left")
        self.info_label = tk.Label(
            card, text="", bg=CARD, fg=MUTED, font=self.f_small,
            justify="left", anchor="w", wraplength=900,
        )
        self.info_label.pack(fill="x", pady=(8, 0))

        # 2. key -----------------------------------------------------------
        card = self._card(body, "2.  Encryption key", row=1)
        self.key_area = tk.Frame(card, bg=CARD)
        self.key_area.pack(fill="x", pady=(6, 0))

        # affine widgets
        self.affine_frame = tk.Frame(self.key_area, bg=CARD)
        tk.Label(self.affine_frame, text="a =", bg=CARD, fg=TEXT, font=self.f_body).pack(side="left")
        self.entry_a = ttk.Entry(self.affine_frame, width=6, font=self.f_body)
        self.entry_a.pack(side="left", padx=(4, 18))
        tk.Label(self.affine_frame, text="b =", bg=CARD, fg=TEXT, font=self.f_body).pack(side="left")
        self.entry_b = ttk.Entry(self.affine_frame, width=6, font=self.f_body)
        self.entry_b.pack(side="left", padx=(4, 18))
        tk.Label(
            self.affine_frame, text="example:  a = 5 ,  b = 8",
            bg=CARD, fg=MUTED, font=self.f_small,
        ).pack(side="left")

        # vigenere widgets
        self.vigenere_frame = tk.Frame(self.key_area, bg=CARD)
        tk.Label(self.vigenere_frame, text="Keyword =", bg=CARD, fg=TEXT, font=self.f_body).pack(side="left")
        self.entry_key = ttk.Entry(self.vigenere_frame, width=24, font=self.f_body)
        self.entry_key.pack(side="left", padx=(4, 18))
        tk.Label(
            self.vigenere_frame, text="example:  LEMON",
            bg=CARD, fg=MUTED, font=self.f_small,
        ).pack(side="left")

        # 3. input ---------------------------------------------------------
        card = self._card(body, "3.  Plaintext / ciphertext input", row=2)
        self.txt_input = self._text_box(card, height=6)
        bottom = tk.Frame(card, bg=CARD)
        bottom.pack(fill="x", pady=(4, 0))
        tk.Label(bottom, textvariable=self.counter, bg=CARD, fg=MUTED, font=self.f_small).pack(side="left")
        ttk.Button(bottom, text="Load example", command=self.on_example).pack(side="right")

        # buttons ----------------------------------------------------------
        buttons = tk.Frame(body, bg=BG)
        buttons.grid(row=3, column=0, sticky="ew", pady=(0, 10))
        self.btn_encrypt = tk.Button(
            buttons, text="Encrypt", command=self.on_encrypt, bg=ACCENT, fg="white",
            activebackground=ACCENT_DARK, activeforeground="white", relief="flat",
            font=self.f_bold, padx=26, pady=8, cursor="hand2",
        )
        self.btn_encrypt.pack(side="left")
        self.btn_decrypt = tk.Button(
            buttons, text="Decrypt", command=self.on_decrypt, bg=NAVY, fg="white",
            activebackground="#0b1f33", activeforeground="white", relief="flat",
            font=self.f_bold, padx=26, pady=8, cursor="hand2",
        )
        self.btn_decrypt.pack(side="left", padx=8)
        self.btn_clear = tk.Button(
            buttons, text="Clear", command=self.on_clear, bg="#ffffff", fg=TEXT,
            activebackground="#e6ecf2", relief="flat", font=self.f_bold,
            padx=26, pady=8, highlightbackground=BORDER, highlightthickness=1,
            cursor="hand2",
        )
        self.btn_clear.pack(side="left")
        ttk.Button(buttons, text="Use ciphertext as input", command=self.on_swap).pack(
            side="right", padx=(8, 0)
        )
        ttk.Button(buttons, text="Copy ciphertext", command=self.on_copy).pack(side="right")

        # 4. outputs -------------------------------------------------------
        out = tk.Frame(body, bg=BG)
        out.grid(row=4, column=0, sticky="nsew")
        out.columnconfigure(0, weight=1)
        out.columnconfigure(1, weight=1)
        out.rowconfigure(0, weight=1)

        card = self._card(out, "Ciphertext (result of encryption)", row=0, column=0, sticky="nsew")
        card.master.grid_configure(padx=(0, 5))
        self.txt_cipher = self._text_box(card, height=5, readonly=True)

        card = self._card(out, "Decrypted text (result of decryption)", row=0, column=1, sticky="nsew")
        card.master.grid_configure(padx=(5, 0))
        self.txt_plain = self._text_box(card, height=5, readonly=True)

        # status bar --------------------------------------------------------
        bar = tk.Frame(self, bg="#dde5ee")
        bar.pack(fill="x", side="bottom")
        self.status_label = tk.Label(
            bar, textvariable=self.status, bg="#dde5ee", fg=TEXT, font=self.f_small,
            anchor="w", padx=14, pady=6,
        )
        self.status_label.pack(fill="x")

        self.txt_input.bind("<KeyRelease>", self._update_counter)
        self.txt_input.bind("<<Paste>>", lambda e: self.after(10, self._update_counter))
        self.txt_input.bind("<ButtonRelease-1>", lambda e: self._update_counter())

    def _text_box(self, parent, height, readonly=False):
        holder = tk.Frame(parent, bg=CARD)
        holder.pack(fill="both", expand=True, pady=(6, 0))
        widget = tk.Text(
            holder, height=height, wrap="word", font=self.f_mono, relief="flat",
            bg="#fbfcfd", fg=TEXT, insertbackground=TEXT, padx=8, pady=6,
            highlightbackground=BORDER, highlightthickness=1,
        )
        scroll = ttk.Scrollbar(holder, orient="vertical", command=widget.yview)
        widget.configure(yscrollcommand=scroll.set)
        widget.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        if readonly:
            widget.configure(state="disabled")
        return widget

    def _center_window(self):
        """Give the window a comfortable size and put it in the middle."""
        self.update_idletasks()
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        width = min(1080, screen_w - 40)
        height = min(830, screen_h - 80)
        x = max(0, (screen_w - width) // 2)
        y = max(0, (screen_h - height) // 3)
        self.geometry("%dx%d+%d+%d" % (width, height, x, y))

    # -- text helpers -----------------------------------------------------
    def _get_text(self, widget):
        if str(widget.cget("state")) == "disabled":
            return widget.get("1.0", "end-1c")
        return widget.get("1.0", "end-1c")

    def _set_text(self, widget, value):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", value)
        widget.configure(state="disabled")

    def _update_counter(self, _event=None):
        text = self.txt_input.get("1.0", "end-1c")
        self.counter.set("%d characters" % len(text))

    def _set_status(self, message, colour=TEXT):
        self.status.set(message)
        self.status_label.configure(fg=colour)

    # -- events -----------------------------------------------------------
    def _on_algo_change(self):
        for child in (self.affine_frame, self.vigenere_frame):
            child.pack_forget()
        if self.algo.get() == "affine":
            self.affine_frame.pack(fill="x")
            self.info_label.configure(text=self.AFFINE_INFO)
            self.entry_a.focus_set()
        else:
            self.vigenere_frame.pack(fill="x")
            self.info_label.configure(text=self.VIGENERE_INFO)
            self.entry_key.focus_set()
        self._set_status("Algorithm changed to %s." % self.algo_name(), MUTED)

    def algo_name(self):
        return "Affine cipher" if self.algo.get() == "affine" else "Vigenere cipher"

    def _read_key(self):
        if self.algo.get() == "affine":
            return validate_affine_key(self.entry_a.get(), self.entry_b.get())
        return validate_vigenere_key(self.entry_key.get())

    def _key_description(self):
        if self.algo.get() == "affine":
            a, b = validate_affine_key(self.entry_a.get(), self.entry_b.get())
            return "a = %d, b = %d" % (a, b)
        return "keyword = %s" % validate_vigenere_key(self.entry_key.get())

    def on_encrypt(self):
        self._update_counter()
        try:
            text = self.txt_input.get("1.0", "end-1c")
            if not text.strip():
                raise CipherError("Please enter the text you want to encrypt.")
            key = self._read_key()
            if self.algo.get() == "affine":
                result = affine_encrypt(text, key[0], key[1])
            else:
                result = vigenere_encrypt(text, key)
        except CipherError as error:
            self._show_error(error)
            return
        except Exception as error:  # unexpected problem, never crash the window
            self._show_error("Unexpected error: %s" % error)
            return

        self._set_text(self.txt_cipher, result)
        self._set_text(self.txt_plain, "")
        self._set_status(
            "Encrypted %d characters with the %s (%s)."
            % (len(text), self.algo_name(), self._key_description()),
            OK,
        )

    def on_decrypt(self):
        self._update_counter()
        try:
            text = self.txt_input.get("1.0", "end-1c")
            if not text.strip():
                raise CipherError("Please enter the text you want to decrypt.")
            key = self._read_key()
            if self.algo.get() == "affine":
                result = affine_decrypt(text, key[0], key[1])
            else:
                result = vigenere_decrypt(text, key)
        except CipherError as error:
            self._show_error(error)
            return
        except Exception as error:
            self._show_error("Unexpected error: %s" % error)
            return

        self._set_text(self.txt_plain, result)
        self._set_status(
            "Decrypted %d characters with the %s (%s)."
            % (len(text), self.algo_name(), self._key_description()),
            OK,
        )

    def on_clear(self):
        self.txt_input.delete("1.0", "end")
        self._set_text(self.txt_cipher, "")
        self._set_text(self.txt_plain, "")
        self.entry_a.delete(0, "end")
        self.entry_b.delete(0, "end")
        self.entry_key.delete(0, "end")
        self._update_counter()
        self._set_status("All fields cleared.", MUTED)
        if self.algo.get() == "affine":
            self.entry_a.focus_set()
        else:
            self.entry_key.focus_set()

    def on_swap(self):
        cipher = self._get_text(self.txt_cipher).strip()
        if not cipher:
            self._set_status("There is no ciphertext to move. Encrypt something first.", ERR)
            return
        self.txt_input.delete("1.0", "end")
        self.txt_input.insert("1.0", cipher)
        self._update_counter()
        self._set_status("Ciphertext copied to the input box. Press Decrypt to check it.", MUTED)

    def on_copy(self):
        cipher = self._get_text(self.txt_cipher)
        if not cipher:
            self._set_status("There is no ciphertext to copy yet.", ERR)
            return
        self.clipboard_clear()
        self.clipboard_append(cipher)
        self._set_status("Ciphertext copied to the clipboard.", MUTED)

    def on_example(self):
        if self.algo.get() == "affine":
            self.entry_a.delete(0, "end")
            self.entry_a.insert(0, "5")
            self.entry_b.delete(0, "end")
            self.entry_b.insert(0, "8")
            sample = "Information Security"
        else:
            self.entry_key.delete(0, "end")
            self.entry_key.insert(0, "LEMON")
            sample = "Attack at dawn!"
        self.txt_input.delete("1.0", "end")
        self.txt_input.insert("1.0", sample)
        self._update_counter()
        self._set_status("Example loaded. Press Encrypt.", MUTED)

    def _show_error(self, error):
        message = str(error)
        self._set_status(message.split("\n")[0], ERR)
        from tkinter import messagebox

        messagebox.showerror("Invalid input", message, parent=self)


def main():
    app = CipherApp()
    app.mainloop()


if __name__ == "__main__":
    main()
