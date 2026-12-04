/* Affine and Vigenere ciphers: JavaScript port of cipher_project.py.
   Same rules, same error messages, same results as the Python program. */
(function (root) {
  "use strict";
  var MOD = 26;
  var VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25];

  function CipherError(message) { this.name = "CipherError"; this.message = message; }
  CipherError.prototype = Object.create(Error.prototype);

  function isLetter(ch) { return /^[A-Za-z]$/.test(ch); }
  function isUpper(ch) { return ch >= "A" && ch <= "Z"; }
  function mod(n, m) { return ((n % m) + m) % m; }
  function shiftLetter(ch, shift) {
    var base = isUpper(ch) ? 65 : 97;
    return String.fromCharCode(mod(ch.charCodeAt(0) - base + shift, MOD) + base);
  }
  function letterIndex(ch) { return ch.toUpperCase().charCodeAt(0) - 65; }
  function gcd(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  function modInverse(a) {
    a = mod(a, MOD);
    for (var x = 1; x < MOD; x++) if ((a * x) % MOD === 1) return x;
    throw new CipherError("a = " + a + " has no inverse modulo " + MOD + ", so the cipher cannot be reversed.");
  }
  function pyStrip(s) { return String(s).replace(/^[\s\u0085\u200b]+|[\s\u0085\u200b]+$/g, "").replace(/^\s+|\s+$/g, ""); }

  function validateAffineKey(aText, bText) {
    aText = pyStrip(aText); bText = pyStrip(bText);
    if (!aText && !bText) throw new CipherError("The key is empty. Enter a value for 'a' and for 'b'.");
    if (!aText) throw new CipherError("The value of 'a' is empty.");
    if (!bText) throw new CipherError("The value of 'b' is empty.");
    var intRe = /^[+-]?\d+$/;
    if (!intRe.test(aText)) throw new CipherError("'a' must be a whole number. You entered: " + aText);
    if (!intRe.test(bText)) throw new CipherError("'b' must be a whole number. You entered: " + bText);
    var a = parseInt(aText, 10), b = parseInt(bText, 10);
    if (!(a >= 0 && a <= 25)) throw new CipherError("'a' must be between 0 and 25. You entered: " + a);
    if (!(b >= 0 && b <= 25)) throw new CipherError("'b' must be between 0 and 25. You entered: " + b);
    if (gcd(mod(a, MOD), MOD) !== 1)
      throw new CipherError("a = " + a + " is not allowed because it shares a factor with 26, so decryption would be impossible.\n\nValid values for a: " + VALID_A.join(", "));
    return [a, b];
  }

  function validateVigenereKey(keyText) {
    var key = pyStrip(keyText);
    if (!key) throw new CipherError("The keyword is empty. Enter a word such as CAIRO.");
    for (var i = 0; i < key.length; i++) {
      var ch = key[i];
      if (ch === " ") throw new CipherError("The keyword must not contain spaces.\nUse a single word, for example CAIRO.");
      if (!isLetter(ch)) throw new CipherError("The keyword must contain English letters only.\nThe character '" + ch + "' is not allowed.");
    }
    return key.toUpperCase();
  }

  function affineEncrypt(text, a, b) {
    a = mod(a, MOD); var out = "";
    for (var ch of text) {
      if (isLetter(ch)) { var x = letterIndex(ch); out += shiftLetter(ch, (a * x + b) - x); } else out += ch;
    }
    return out;
  }
  function affineDecrypt(text, a, b) {
    a = mod(a, MOD); var inv = modInverse(a), out = "";
    for (var ch of text) {
      if (isLetter(ch)) { var y = letterIndex(ch); var x = mod(inv * (y - b), MOD); out += shiftLetter(ch, x - y); } else out += ch;
    }
    return out;
  }
  function vigenere(text, key, decrypt) {
    key = String(key).toUpperCase();
    if (!key) throw new CipherError("The keyword is empty. Enter a word such as CAIRO.");
    var shifts = Array.from(key).map(letterIndex), out = "", i = 0;
    for (var ch of text) {
      if (isLetter(ch)) { var s = shifts[i % shifts.length]; if (decrypt) s = -s; out += shiftLetter(ch, s); i++; } else out += ch;
    }
    return out;
  }
  function emptyCheck(text) { if (!pyStrip(text)) throw new CipherError("The text is empty."); }

  function encrypt(algo, text, key) {
    if (algo === "affine") { var k = validateAffineKey(key[0], key[1]); emptyCheck(text); return affineEncrypt(text, k[0], k[1]); }
    if (algo === "vigenere") { var w = validateVigenereKey(key); emptyCheck(text); return vigenere(text, w, false); }
    throw new CipherError("Unknown algorithm: " + algo);
  }
  function decrypt(algo, text, key) {
    if (algo === "affine") { var k = validateAffineKey(key[0], key[1]); emptyCheck(text); return affineDecrypt(text, k[0], k[1]); }
    if (algo === "vigenere") { var w = validateVigenereKey(key); emptyCheck(text); return vigenere(text, w, true); }
    throw new CipherError("Unknown algorithm: " + algo);
  }

  var api = { CipherError: CipherError, encrypt: encrypt, decrypt: decrypt, VALID_A: VALID_A };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Ciphers = api;
})(typeof window !== "undefined" ? window : globalThis);
