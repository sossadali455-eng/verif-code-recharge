# Recharge Code Verifier

A command-line Python script that prompts for a 13-digit recharge code, validates its format and mathematical rules, checks whether it has already been used, and records valid codes in `codes.txt`.

## Features

* **Input Format Check:** Ensures the entered code consists of digits only and is exactly 13 characters long before verification.
* **Code Validation Rules (`verif`):** Splits the 13-digit code into three segments (`ch[0:3]`, `ch[3:8]`, `ch[8:]`), converts the middle segment to binary (`convert`), counts `'0'` bits (`nombre`), and passes if any of these conditions hold:
  * The third segment is divisible by the first segment.
  * The first segment is a prime number (`premier`).
  * The binary representation of the middle segment contains more than eight `'0'` characters.
* **Duplicate Prevention & Logging:** Checks `codes.txt` (`exist`) to block already-used codes and appends newly validated codes to `codes.txt`.

## Project Files

* `verifcode.py` – Input loop, code validation rules, base conversion, prime checker, and file logging logic.
* `codes.txt` – Text file storing previously used/recorded 13-digit codes.

## How to Run

1. Make sure `verifcode.py` and `codes.txt` are in the same directory.
2. Run the script:
   ```bash
   python verifcode.py
