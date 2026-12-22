# Password Strength Checker

A Python command-line tool that rates passwords and checks for data leaks.

## Features
- Score out of 7 with tips to improve
- Leak check using the Have I Been Pwned "Pwned Passwords" API
- Random password generator using the `secrets` module
- Unit tests

## Privacy
Only the first 5 characters of the password's SHA-1 hash are sent to the API.
The password is never sent or saved.

## How to run
    python checker.py

## Run the tests
    python -m unittest

This is a learning project. Don't enter your real passwords.
