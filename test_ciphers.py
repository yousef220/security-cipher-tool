"""
Test cases for cipher_project.py

Run:  python test_ciphers.py

Every case is executed through the same functions the graphical interface
uses (encrypt() / decrypt() in cipher_project.py), so the tests check the real
behaviour of the program and not a copy of it.

Covered for each algorithm (as the project brief asks):
    * encryption of normal text
    * successful decryption and recovery of the original message
    * testing with different keys
    * handling empty inputs
    * handling invalid keys or inputs
"""

import sys
import unittest

from cipher_project import (
    CipherError,
    decrypt,
    encrypt,
)


def case(cid, algorithm, title, text, key, op="encrypt", expected=None, expect_error=None):
    """Build one test case."""
    return {
        "id": cid,
        "algorithm": algorithm,
        "title": title,
        "text": text,
        "key": key,
        "op": op,
        "expected": expected,
        "expect_error": expect_error,
    }


AFFINE = "Affine"
VIGENERE = "Vigenere"

CASES = [
    # ---------------- Affine cipher ----------------
    case("A1", AFFINE, "Encrypt normal text", "HELLO", ("5", "8"),
         expected="RCLLA"),
    case("A2", AFFINE, "Decrypt and recover the original text", "RCLLA", ("5", "8"),
         op="decrypt", expected="HELLO"),
    case("A3", AFFINE, "Encrypt with a different key (a=7, b=3)", "SECURITY", ("7", "3"),
         expected="ZFRNSHGP"),
    case("A4", AFFINE, "Encrypt with a different key (a=11, b=2)", "SECURITY", ("11", "2"),
         expected="SUYOHMDG"),
    case("A5", AFFINE, "Keep the case and the punctuation", "Hello, World!", ("5", "8"),
         expected="Rclla, Oaplx!"),
    case("A6", AFFINE, "Encrypt and decrypt a full sentence", "The quick brown fox jumps over the lazy dog",
         ("7", "3"), op="roundtrip"),
    case("A7", AFFINE, "Text with digits only is left unchanged", "12345", ("5", "8"),
         expected="12345"),
    case("A8", AFFINE, "Empty text is rejected", "", ("5", "8"),
         expect_error="text is empty"),
    case("A9", AFFINE, "Key a=2 is rejected (not coprime with 26)", "HELLO", ("2", "8"),
         expect_error="not allowed"),
    case("A10", AFFINE, "Key a=13 is rejected (not coprime with 26)", "HELLO", ("13", "8"),
         expect_error="not allowed"),
    case("A11", AFFINE, "Key b=30 is rejected (outside 0-25)", "HELLO", ("5", "30"),
         expect_error="between 0 and 25"),
    case("A12", AFFINE, "Non numeric key is rejected", "HELLO", ("x", "8"),
         expect_error="whole number"),
    case("A13", AFFINE, "Empty key fields are rejected", "HELLO", ("", ""),
         expect_error="key is empty"),
    case("A14", AFFINE, "Key a=31 is rejected (outside 0-25)", "HELLO", ("31", "8"),
         expect_error="between 0 and 25"),

    # ---------------- Vigenere cipher ----------------
    case("V1", VIGENERE, "Lecture example: keyword 'deceptive'",
         "wearediscoveredsaveyourself", "deceptive",
         expected="zicvtwqngrzgvtwavzhcqyglmgj"),
    case("V2", VIGENERE, "Decrypt the lecture example and recover the text",
         "zicvtwqngrzgvtwavzhcqyglmgj", "deceptive",
         op="decrypt", expected="wearediscoveredsaveyourself"),
    case("V3", VIGENERE, "Encrypt with a different key (LEMON)", "ATTACKATDAWN", "LEMON",
         expected="LXFOPVEFRNHR"),
    case("V4", VIGENERE, "Encrypt a sentence with the key SECRET", "Information Security", "SECRET",
         expected="Arhfvfsxkfr Lwgwimmq"),
    case("V5", VIGENERE, "Keyword longer than the text", "Hi", "SECURITY",
         expected="Zm"),
    case("V6", VIGENERE, "Round trip with punctuation and mixed case", "Meet me at 5:00 PM, ok?",
         "PASCAL", op="roundtrip"),
    case("V7", VIGENERE, "Empty text is rejected", "", "LEMON",
         expect_error="text is empty"),
    case("V8", VIGENERE, "Empty keyword is rejected", "HELLO", "",
         expect_error="keyword is empty"),
    case("V9", VIGENERE, "Keyword with a digit is rejected", "HELLO", "KEY1",
         expect_error="letters only"),
    case("V10", VIGENERE, "Keyword with a space is rejected", "HELLO", "KEY WORD",
         expect_error="spaces"),
    case("V11", VIGENERE, "Keyword with a symbol is rejected", "HELLO", "KEY!",
         expect_error="letters only"),
    case("V12", VIGENERE, "Space does not use a letter of the key", "AB CD", "KEY",
         expected="KF AN"),
]


def execute(item):
    """Run one case and return the actual result (or raise CipherError)."""
    algorithm = "affine" if item["algorithm"] == AFFINE else "vigenere"
    if item["op"] == "encrypt":
        return encrypt(algorithm, item["text"], item["key"])
    if item["op"] == "decrypt":
        return decrypt(algorithm, item["text"], item["key"])
    # round trip: encrypt then decrypt, the answer must be the original text
    cipher = encrypt(algorithm, item["text"], item["key"])
    return decrypt(algorithm, cipher, item["key"])


def run_all():
    """Execute every case and return a list of result dictionaries."""
    results = []
    for item in CASES:
        record = dict(item)
        if item["expect_error"]:
            try:
                execute(item)
            except CipherError as error:
                message = str(error)
                passed = item["expect_error"].lower() in message.lower()
                record["actual"] = "Rejected: " + message.split("\n")[0]
                record["passed"] = passed
            except Exception as error:  # noqa: BLE001 - any other error is a failure
                record["actual"] = "Unexpected error: %s" % error
                record["passed"] = False
            else:
                record["actual"] = "No error raised"
                record["passed"] = False
        else:
            expected = item["text"] if item["op"] == "roundtrip" else item["expected"]
            record["expected"] = expected
            try:
                actual = execute(item)
            except Exception as error:  # noqa: BLE001
                record["actual"] = "Unexpected error: %s" % error
                record["passed"] = False
            else:
                record["actual"] = actual
                record["passed"] = actual == expected
        results.append(record)
    return results


def format_key(key):
    if isinstance(key, tuple):
        return "a=%s, b=%s" % key
    return "keyword=%s" % (key if key else "(empty)")


def shorten(value, width=34):
    value = str(value).replace("\n", " ")
    if len(value) <= width:
        return value
    return value[: width - 3] + "..."


def print_table(results):
    headers = ("ID", "Algorithm", "Test case", "Input", "Key", "Expected", "Actual", "Result")
    widths = (4, 9, 40, 34, 20, 34, 34, 6)
    line = "-" * (sum(widths) + 3 * len(widths))
    print(line)
    print(" | ".join(h.ljust(w) for h, w in zip(headers, widths)))
    print(line)
    for r in results:
        row = (
            r["id"],
            r["algorithm"],
            shorten(r["title"], widths[2]),
            shorten(r["text"] if r["text"] else "(empty)", widths[3]),
            shorten(format_key(r["key"]), widths[4]),
            shorten(r.get("expected") if r.get("expected") is not None else "error message", widths[5]),
            shorten(r["actual"], widths[6]),
            "PASS" if r["passed"] else "FAIL",
        )
        print(" | ".join(str(v).ljust(w) for v, w in zip(row, widths)))
    print(line)


class CipherProjectTests(unittest.TestCase):
    """Standard unittest wrapper: run with  python -m unittest test_ciphers"""

    def test_all_cases(self):
        for record in run_all():
            with self.subTest(case=record["id"], title=record["title"]):
                self.assertTrue(
                    record["passed"],
                    msg="%s failed: expected %r, got %r"
                    % (record["id"], record.get("expected"), record.get("actual")),
                )


def main():
    results = run_all()
    print_table(results)
    passed = sum(1 for r in results if r["passed"])
    failed = len(results) - passed
    print()
    print("Total cases: %d    Passed: %d    Failed: %d" % (len(results), passed, failed))
    for algorithm in (AFFINE, VIGENERE):
        count = sum(1 for r in results if r["algorithm"] == algorithm)
        ok = sum(1 for r in results if r["algorithm"] == algorithm and r["passed"])
        print("  %-9s %d cases, %d passed" % (algorithm, count, ok))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
