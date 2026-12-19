<div align="center">
  <h1>ENIGMA GENERATOR</h1>
  <p><strong>Turn plain text into the unknown.</strong></p>
  <p>A lightweight desktop text-obfuscation playground powered by three classic cipher methods.</p>
</div>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Interface" src="https://img.shields.io/badge/Interface-Tkinter-6C63FF">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-2ea44f">
  <img alt="Dependencies" src="https://img.shields.io/badge/Dependencies-Standard%20Library-informational">
</p>

## Overview

Enigma Generator is a local Python desktop application that transforms text into less immediately readable output. It offers exactly three methods: Caesar Shift, Fibonacci Shift, and Vigenere Cipher. The application accepts ordinary text in either uppercase or lowercase, preserves the original letter case, and leaves spaces, punctuation, and digits unchanged.

## Features

- Three selectable cipher methods—no additional modes.
- Encrypt and decrypt operations.
- Case-preserving transformations.
- Spaces, punctuation, and digits remain unchanged.
- Copy, clear, and swap-result actions.
- English-language Tkinter interface with a dark, understated visual style.
- Local processing; text is not transmitted to a server.
- No third-party Python dependencies.

## Cipher methods

| Method | Key | How it works |
|---|---|---|
| Caesar Shift | Whole number | Shifts each English letter by a fixed number of alphabet positions. |
| Fibonacci Shift | None | Shifts successive letters by Fibonacci values modulo 26, starting with 1, 1. Non-letters do not advance the sequence. |
| Vigenere Cipher | A-Z keyword | Applies repeating key-letter shifts to successive English letters. |

All three methods are reversible when the same method and key are used for decryption.

## Requirements

- Python 3.10 or newer.
- Tkinter support in the Python installation.
- Windows, macOS, or Linux with a graphical desktop session.

Tkinter is included with many Python distributions. Some Linux distributions package it separately (often as `python3-tk`).

## Installation and usage

1. Clone or download this repository.
2. Open a terminal in the repository directory.
3. Run the application:

```bash
python src/app.py
```

4. Choose one of the three cipher methods.
5. Enter a key when required:
   - Caesar Shift: an integer, such as `3`.
   - Fibonacci Shift: no key required.
   - Vigenere Cipher: an English-letter keyword, such as `LEMON`.
6. Select **Encrypt** or **Decrypt**, enter text, and click **TRANSFORM TEXT**.
7. Use **COPY RESULT** to copy the output, or **SWAP** to move it back into the input and switch the operation.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
enigma-generator/
├── README.md
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── app.py
│   └── ciphers.py
└── tests/
    └── test_ciphers.py
```

## Security and limitations

**These are classical educational ciphers, not modern cryptography.** They do not protect confidential information against an attacker. Do not use this application to secure passwords, private messages, financial data, or other sensitive information.

Only English letters A-Z are transformed. Other characters are preserved as-is. The application accepts text through its input field; it does not import files or process binary data.

## License

Distributed under the MIT License. See [LICENSE](LICENSE).

## Connect with me

- GitHub: [danangsiseka](https://github.com/danangsiseka)
- Personal website: [danangsiseka.github.io](https://danangsiseka.github.io)

---

**Repository No. 15**  
**Developed under the direction of Danang Siseka.**
