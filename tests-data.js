window.PY_CASES=[
 {
  "id": "A1",
  "algorithm": "Affine",
  "title": "Encrypt normal text",
  "text": "HELLO",
  "key": [
   "5",
   "8"
  ],
  "op": "encrypt",
  "expected": "RCLLA",
  "expect_error": null,
  "actual": "RCLLA",
  "passed": true
 },
 {
  "id": "A2",
  "algorithm": "Affine",
  "title": "Decrypt and recover the original text",
  "text": "RCLLA",
  "key": [
   "5",
   "8"
  ],
  "op": "decrypt",
  "expected": "HELLO",
  "expect_error": null,
  "actual": "HELLO",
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
  "text": "Hello, World!",
  "key": [
   "5",
   "8"
  ],
  "op": "encrypt",
  "expected": "Rclla, Oaplx!",
  "expect_error": null,
  "actual": "Rclla, Oaplx!",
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
  "text": "HELLO",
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
  "text": "HELLO",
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
  "text": "HELLO",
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
  "text": "HELLO",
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
  "text": "HELLO",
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
  "text": "HELLO",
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
  "title": "Lecture example: keyword 'deceptive'",
  "text": "wearediscoveredsaveyourself",
  "key": "deceptive",
  "op": "encrypt",
  "expected": "zicvtwqngrzgvtwavzhcqyglmgj",
  "expect_error": null,
  "actual": "zicvtwqngrzgvtwavzhcqyglmgj",
  "passed": true
 },
 {
  "id": "V2",
  "algorithm": "Vigenere",
  "title": "Decrypt the lecture example and recover the text",
  "text": "zicvtwqngrzgvtwavzhcqyglmgj",
  "key": "deceptive",
  "op": "decrypt",
  "expected": "wearediscoveredsaveyourself",
  "expect_error": null,
  "actual": "wearediscoveredsaveyourself",
  "passed": true
 },
 {
  "id": "V3",
  "algorithm": "Vigenere",
  "title": "Encrypt with a different key (LEMON)",
  "text": "ATTACKATDAWN",
  "key": "LEMON",
  "op": "encrypt",
  "expected": "LXFOPVEFRNHR",
  "expect_error": null,
  "actual": "LXFOPVEFRNHR",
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
  "key": "LEMON",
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
  "text": "HELLO",
  "key": "",
  "op": "encrypt",
  "expected": null,
  "expect_error": "keyword is empty",
  "actual": "Rejected: The keyword is empty. Enter a word such as LEMON.",
  "passed": true
 },
 {
  "id": "V9",
  "algorithm": "Vigenere",
  "title": "Keyword with a digit is rejected",
  "text": "HELLO",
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
  "text": "HELLO",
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
  "text": "HELLO",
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
