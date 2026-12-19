# Danang Siseka. 2026-12-19T06:56:04Z. Enigma Cipher Engine. Reversible text transformations for the Enigma Generator desktop application. Python. Status: Complete

from __future__ import annotations

import string


# ===== CIPHER CONSTANTS =====
# Begin — CIPHER CONSTANTS
# Shared alphabet definitions for the supported text ciphers.
# Last Modified: 2026-12-19T06:56:04Z
ALPHABET = string.ascii_uppercase
ALPHABET_SIZE = len(ALPHABET)


# End — CIPHER CONSTANTS

# ===== INPUT VALIDATION =====
# Begin — INPUT VALIDATION
# Validate cipher-specific keys before transforming text.
# Last Modified: 2026-12-19T06:56:04Z

def validate_caesar_key(key: str) -> int:
    """Return a normalized Caesar shift or raise ValueError."""
    try:
        return int(key.strip()) % ALPHABET_SIZE
    except (AttributeError, ValueError) as exc:
        raise ValueError("Caesar shift must be a whole number.") from exc


def validate_vigenere_key(key: str) -> str:
    """Normalize a Vigenere key and require ASCII letters only."""
    normalized = key.strip().upper()
    if not normalized or any(character not in ALPHABET for character in normalized):
        raise ValueError("Vigenere key must contain English letters A-Z only.")
    return normalized


# End — INPUT VALIDATION

# ===== CIPHER TRANSFORMATIONS =====
# Begin — CIPHER TRANSFORMATIONS
# Apply reversible transformations to letters while preserving other characters.
# Last Modified: 2026-12-19T06:56:04Z

def _shift_character(character: str, shift: int) -> str:
    """Shift one ASCII letter and preserve its original case."""
    alphabet = string.ascii_uppercase if character.isupper() else string.ascii_lowercase
    index = alphabet.find(character)
    if index < 0:
        return character
    return alphabet[(index + shift) % ALPHABET_SIZE]


def caesar_cipher(text: str, shift: int, *, decrypt: bool = False) -> str:
    """Encrypt or decrypt text using a constant Caesar shift."""
    direction = -1 if decrypt else 1
    return "".join(
        _shift_character(character, direction * shift)
        if character in string.ascii_letters else character
        for character in text
    )


def fibonacci_cipher(text: str, *, decrypt: bool = False) -> str:
    """Use successive Fibonacci numbers modulo 26 as per-letter shifts.

    The first two alphabetic characters use shifts 1 and 1. Non-letters are
    preserved and do not consume a position in the Fibonacci sequence.
    """
    first, second = 1, 1
    direction = -1 if decrypt else 1
    output: list[str] = []

    for character in text:
        if character not in string.ascii_letters:
            output.append(character)
            continue
        output.append(_shift_character(character, direction * (first % ALPHABET_SIZE)))
        first, second = second, first + second

    return "".join(output)


def vigenere_cipher(text: str, key: str, *, decrypt: bool = False) -> str:
    """Encrypt or decrypt text using a repeating Vigenere keyword."""
    normalized_key = validate_vigenere_key(key)
    direction = -1 if decrypt else 1
    key_index = 0
    output: list[str] = []

    for character in text:
        if character not in string.ascii_letters:
            output.append(character)
            continue
        shift = ALPHABET.index(normalized_key[key_index % len(normalized_key)])
        output.append(_shift_character(character, direction * shift))
        key_index += 1

    return "".join(output)


# End — CIPHER TRANSFORMATIONS

# ===== PUBLIC API =====
# Begin — PUBLIC API
# Provide one stable entry point for the desktop interface and tests.
# Last Modified: 2026-12-19T06:56:04Z

def transform_text(text: str, method: str, key: str = "", *, decrypt: bool = False) -> str:
    """Transform text with one of the three supported cipher methods."""
    if not isinstance(text, str):
        raise TypeError("Input must be text.")
    if not text:
        raise ValueError("Enter some text before transforming it.")

    selected_method = method.strip().lower()
    if selected_method == "caesar":
        return caesar_cipher(text, validate_caesar_key(key), decrypt=decrypt)
    if selected_method == "fibonacci":
        return fibonacci_cipher(text, decrypt=decrypt)
    if selected_method == "vigenere":
        return vigenere_cipher(text, key, decrypt=decrypt)
    raise ValueError("Choose one of the three available cipher methods.")


# End — PUBLIC API
# ----- Technical Notes -----
# These classical ciphers provide obfuscation and learning value, not modern security.
# Code Link: Not yet published
# Developed by Danang Siseka
