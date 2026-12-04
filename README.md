<p align="center"><img src="assets/banner.png" alt="Encryption & Decryption Tool" width="100%"></p>

# Encryption & Decryption Tool

**A tool that encrypts and decrypts text with the Affine cipher and the Vigenère cipher, with key validation, error handling and 26 tests.**

CSE241 Security of Information Systems · Course Project, Option 1 · New Mansoura University

**Live demo, video, report and downloads:** https://yousef220.github.io/security-cipher-tool/

![QR code for the live page](assets/Cipher-Tool-QR.png)

| Team member |
|---|
| Yousef Mohamed Elsayed |
| Mohamed Hassan Elmowafy |
| Ibrahim Qamh |
| Ahmed Abdelaziz |

## What it does

Choose an algorithm, type the text and the key, then press **Encrypt**, **Decrypt** or **Clear**. The ciphertext and the decrypted text appear in separate boxes. The program checks the key for the chosen algorithm and reports empty or invalid input with a clear message instead of failing.

There are two versions that follow the same rules:

* **Desktop program**: `cipher_project.py`, Python with tkinter, one file, no extra packages.
* **Browser demo**: `index.html` and `ciphers.js`, a JavaScript version you can try on the live page.

## Quick start

1. Install Python 3.8 or newer (tkinter is included in the standard Windows installer).
2. Download `cipher_project.py`.
3. Run `python cipher_project.py`.

To run the tests: `python test_ciphers.py` (prints the table) or `python -m unittest test_ciphers`.

## The algorithms

| | Affine cipher | Vigenère cipher |
|---|---|---|
| Encrypt | C = (a × P + b) mod 26 | C = (P + K) mod 26 |
| Decrypt | P = a⁻¹ × (C − b) mod 26 | P = (C − K) mod 26 |
| Key | Two numbers (a, b) | One word of English letters |
| Key rule | a coprime with 26: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25. b from 0 to 25 | Letters only, not empty, no spaces |
| Example | CYBER with (5, 8) gives SYNCP | MEETATNOON with CAIRO gives OEMKOVNWFB |

Letters keep their case. Spaces, digits and punctuation pass through unchanged.

## Key validation and errors

| Situation | Result |
|---|---|
| Affine: a or b empty, not a whole number, or outside 0 to 25 | Rejected with a message |
| Affine: a shares a factor with 26 (for example 2, 4, 13) | Rejected, the message lists the valid values of a |
| Vigenère: empty keyword, or a space, digit or symbol in it | Rejected with a message |
| Empty or blank text | Rejected: "The text is empty" |

## Tests

26 cases: 14 for Affine and 12 for Vigenère. Each algorithm covers normal encryption, decryption back to the original, different keys, empty input and invalid keys. **All 26 pass.** The expected values were calculated by hand and checked with a separate calculation.

The JavaScript version was cross-checked against the Python program on the 26 named cases plus 800 random cases (valid and invalid keys, symbols, tabs, non-English letters). Result: 0 differences, including identical error messages. You can run all 26 tests in the browser from the live page.

## Files in this package

| File | What it is |
|---|---|
| `cipher_project.py` | The desktop program (run this) |
| `test_ciphers.py` | The 26 test cases |
| `Test-Report.docx` | Test report in Word format |
| `explanation-ar.md` | Explanation in Arabic for the discussion |
| `index.html`, `ciphers.js`, `tests-data.js` | The browser demo |
| `docs/Cipher-Tool-Technical-Report.pdf` | Technical report |
| `docs/Cipher-Tool-Presentation.pptx` | Editable slides |
| `docs/Cipher-Tool-Slides.pdf` | Slides as PDF |
| `docs/Cipher-Tool-Explainer-Video.mp4` | Explainer video, Arabic narration |
| `docs/Cipher-Tool-all-files.zip` | Everything in one zip |

## Limits

Affine and Vigenère are classical ciphers for learning. Affine has only 312 keys. Vigenère can be broken on long messages. Real systems use algorithms such as AES.

## Team

Yousef Mohamed Elsayed · Mohamed Hassan Elmowafy · Ibrahim Qamh · Ahmed Abdelaziz
New Mansoura University
