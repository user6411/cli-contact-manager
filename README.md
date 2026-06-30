# CLI Contact Book Manager

A lightweight, terminal-based Contact Book application written in Python. This project demonstrates core programming concepts including dictionary manipulation, error handling, and robust user input validation.

## 🚀 Features

- **Find Contact:** Search for existing contacts by name (case-insensitive).
- **Add Contact:** Add new contacts with strict validation (removes spaces/dashes, ensures exactly 9 digits, prevents character entry).
- **Delete Contact:** Safely remove contacts from the dictionary.
- **Show All:** View the formatted list of all saved contacts.
- **Error Handling:** Uses `try-except` blocks to handle non-integer menu selections and prevents application crashes.

## 🛠️ Concepts Learned

- Python Dictionaries (`.keys()`, `.items()`, `del`)
- Control Flow (`while True`, `if-elif-else`, `break`, `continue`)
- Exception Handling (`try-except-else` for `ValueError`)
- String Cleansing (`.replace()`, `.lower()`, `.strip()`, `.title()`)
