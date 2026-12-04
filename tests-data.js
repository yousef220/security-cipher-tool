window.PY_CASES=[
 {
  "id": "A1",
  "algorithm": "Affine",
  "title": "Encrypt normal text",
  "text": "CYBER",
  "key": [
   "5",
   "8"
  ],
  "op": "encrypt",
  "expected": "SYNCP",
  "expect_error": null,
  "actual": "SYNCP",
  "passed": true
 },
 {
  "id": "A2",
  "algorithm": "Affine",
  "title": "Decrypt and recover the original text",
  "text": "SYNCP",
  "key": [
   "5",
   "8"
  ],
  "op": "decrypt",
  "expected": "CYBER",
  "expect_error": null,
  "actual": "CYBER",
  "passed": true
 },
 {
  "id": "A3",
  "algorithm": "Affine",
  "title": "Encrypt with a different key (a=7, b=3)",
  "text": "SECURITY",
  "key": [
   "7",
   "3"
  ],
  "op": "encrypt",
  "expected": "ZFRNSHGP",
  "expect_error": null,
  "actual": "ZFRNSHGP",
  "passed": true
 },
 {
  "id": "A4",
  "algorithm": "Affine",
  "title": "Encrypt with a different key (a=11, b=2)",
  "text": "SECURITY",
  "key": [
   "11",
   "2"
  ],
  "op": "encrypt",
  "expected": "SUYOHMDG",
  "expect_error": null,
  "actual": "SUYOHMDG",
  "passed": true
 },
 {
  "id": "A5",
  "algorithm": "Affine",
  "title": "Keep the case and the punctuation",
  "text": "Meet me at 9 pm, Cairo!",
  "key": [
   "5",
   "8"
  ],
  "op": "encrypt",
  "expected": "Qccz qc iz 9 fq, Siwpa!",
  "expect_error": null,
  "actual": "Qccz qc iz 9 fq, Siwpa!",
  "passed": true
 },
 {
  "id": "A6",
  "algorithm": "Affine",
  "title": "Encrypt and decrypt a full sentence",
  "text": "The quick brown fox jumps over the lazy dog",
  "key": [
   "7",
   "3"
  ],
  "op": "roundtrip",
  "expected": "The quick brown fox jumps over the lazy dog",
  "expect_error": null,
  "actual": "The quick brown fox jumps over the lazy dog",
  "passed": true
 },
 {
  "id": "A7",
  "algorithm": "Affine",
  "title": "Text with digits only is left unchanged",
  "text": "12345",
  "key": [
   "5",
   "8"
  ],
  "op": "encrypt",
  "expected": "12345",
  "expect_error": null,
  "actual": "12345",
  "passed": true
 },
 {
  "id": "A8",
  "algorithm": "Affine",
  "title": "Empty text is rejected",
  "text": "",
  "key": [
   "5",
   "8"
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "text is empty",
  "actual": "Rejected: The text is empty.",
  "passed": true
 },
 {
  "id": "A9",
  "algorithm": "Affine",
  "title": "Key a=2 is rejected (not coprime with 26)",
  "text": "CYBER",
  "key": [
   "2",
   "8"
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "not allowed",
  "actual": "Rejected: a = 2 is not allowed because it shares a factor with 26, so decryption would be impossible.",
  "passed": true
 },
 {
  "id": "A10",
  "algorithm": "Affine",
  "title": "Key a=13 is rejected (not coprime with 26)",
  "text": "CYBER",
  "key": [
   "13",
   "8"
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "not allowed",
  "actual": "Rejected: a = 13 is not allowed because it shares a factor with 26, so decryption would be impossible.",
  "passed": true
 },
 {
  "id": "A11",
  "algorithm": "Affine",
  "title": "Key b=30 is rejected (outside 0-25)",
  "text": "CYBER",
  "key": [
   "5",
   "30"
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "between 0 and 25",
  "actual": "Rejected: 'b' must be between 0 and 25. You entered: 30",
  "passed": true
 },
 {
  "id": "A12",
  "algorithm": "Affine",
  "title": "Non numeric key is rejected",
  "text": "CYBER",
  "key": [
   "x",
   "8"
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "whole number",
  "actual": "Rejected: 'a' must be a whole number. You entered: x",
  "passed": true
 },
 {
  "id": "A13",
  "algorithm": "Affine",
  "title": "Empty key fields are rejected",
  "text": "CYBER",
  "key": [
   "",
   ""
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "key is empty",
  "actual": "Rejected: The key is empty. Enter a value for 'a' and for 'b'.",
  "passed": true
 },
 {
  "id": "A14",
  "algorithm": "Affine",
  "title": "Key a=31 is rejected (outside 0-25)",
  "text": "CYBER",
  "key": [
   "31",
   "8"
  ],
  "op": "encrypt",
  "expected": null,
  "expect_error": "between 0 and 25",
  "actual": "Rejected: 'a' must be between 0 and 25. You entered: 31",
  "passed": true
 },
 {
  "id": "V1",
  "algorithm": "Vigenere",
  "title": "Encrypt a short message with the key CAIRO",
  "text": "MEETATNOON",
  "key": "CAIRO",
  "op": "encrypt",
  "expected": "OEMKOVNWFB",
  "expect_error": null,
  "actual": "OEMKOVNWFB",
  "passed": true
 },
 {
  "id": "V2",
  "algorithm": "Vigenere",
  "title": "Decrypt it and recover the message",
  "text": "OEMKOVNWFB",
  "key": "CAIRO",
  "op": "decrypt",
  "expected": "MEETATNOON",
  "expect_error": null,
  "actual": "MEETATNOON",
  "passed": true
 },
 {
  "id": "V3",
  "algorithm": "Vigenere",
  "title": "Encrypt with a different key (NILE)",
  "text": "SENDTHEFILES",
  "key": "NILE",
  "op": "encrypt",
  "expected": "FMYHGPPJVTPW",
  "expect_error": null,
  "actual": "FMYHGPPJVTPW",
  "passed": true
 },
 {
  "id": "V4",
  "algorithm": "Vigenere",
  "title": "Encrypt a sentence with the key SECRET",
  "text": "Information Security",
  "key": "SECRET",
  "op": "encrypt",
  "expected": "Arhfvfsxkfr Lwgwimmq",
  "expect_error": null,
  "actual": "Arhfvfsxkfr Lwgwimmq",
  "passed": true
 },
 {
  "id": "V5",
  "algorithm": "Vigenere",
  "title": "Keyword longer than the text",
  "text": "Hi",
  "key": "SECURITY",
  "op": "encrypt",
  "expected": "Zm",
  "expect_error": null,
  "actual": "Zm",
  "passed": true
 },
 {
  "id": "V6",
  "algorithm": "Vigenere",
  "title": "Round trip with punctuation and mixed case",
  "text": "Meet me at 5:00 PM, ok?",
  "key": "PASCAL",
  "op": "roundtrip",
  "expected": "Meet me at 5:00 PM, ok?",
  "expect_error": null,
  "actual": "Meet me at 5:00 PM, ok?",
  "passed": true
 },
 {
  "id": "V7",
  "algorithm": "Vigenere",
  "title": "Empty text is rejected",
  "text": "",
  "key": "CAIRO",
  "op": "encrypt",
  "expected": null,
  "expect_error": "text is empty",
  "actual": "Rejected: The text is empty.",
  "passed": true
 },
 {
  "id": "V8",
  "algorithm": "Vigenere",
  "title": "Empty keyword is rejected",
  "text": "CYBER",
  "key": "",
  "op": "encrypt",
  "expected": null,
  "expect_error": "keyword is empty",
  "actual": "Rejected: The keyword is empty. Enter a word such as CAIRO.",
  "passed": true
 },
 {
  "id": "V9",
  "algorithm": "Vigenere",
  "title": "Keyword with a digit is rejected",
  "text": "CYBER",
  "key": "KEY1",
  "op": "encrypt",
  "expected": null,
  "expect_error": "letters only",
  "actual": "Rejected: The keyword must contain English letters only.",
  "passed": true
 },
 {
  "id": "V10",
  "algorithm": "Vigenere",
  "title": "Keyword with a space is rejected",
  "text": "CYBER",
  "key": "KEY WORD",
  "op": "encrypt",
  "expected": null,
  "expect_error": "spaces",
  "actual": "Rejected: The keyword must not contain spaces.",
  "passed": true
 },
 {
  "id": "V11",
  "algorithm": "Vigenere",
  "title": "Keyword with a symbol is rejected",
  "text": "CYBER",
  "key": "KEY!",
  "op": "encrypt",
  "expected": null,
  "expect_error": "letters only",
  "actual": "Rejected: The keyword must contain English letters only.",
  "passed": true
 },
 {
  "id": "V12",
  "algorithm": "Vigenere",
  "title": "Space does not use a letter of the key",
  "text": "AB CD",
  "key": "KEY",
  "op": "encrypt",
  "expected": "KF AN",
  "expect_error": null,
  "actual": "KF AN",
  "passed": true
 }
];
