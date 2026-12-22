"""Password Strength Checker: scoring, leak check and password generator."""

import getpass
import hashlib
import secrets
import string
import urllib.request

API_URL = "https://api.pwnedpasswords.com/range/"


def check_strength(password):
    """Return (score out of 7, list of tips)."""
    score = 0
    tips = []

    # Length: 1 point each for reaching 8, 12 and 16 characters
    score += sum(len(password) >= size for size in (8, 12, 16))
    if len(password) < 12:
        tips.append("Use at least 12 characters.")

    checks = [
        (str.islower, "Add a lowercase letter."),
        (str.isupper, "Add a capital letter."),
        (str.isdigit, "Add a number."),
        (lambda c: not c.isalnum(), "Add a symbol."),
    ]
    for test, tip in checks:
        if any(test(c) for c in password):
            score += 1
        else:
            tips.append(tip)

    return score, tips


def breach_count(password):
    """How many times the password appears in known data leaks.

    Only the first 5 characters of its SHA-1 hash are sent, never the password.
    """
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = digest[:5], digest[5:]
    request = urllib.request.Request(API_URL + prefix,
                                     headers={"User-Agent": "password-checker"})
    with urllib.request.urlopen(request, timeout=10) as response:
        for line in response.read().decode("utf-8").splitlines():
            found, count = line.split(":")
            if found == suffix:
                return int(count)
    return 0


def rating(score, leaks):
    if leaks:
        return "Very weak (found in data leaks)"
    if score <= 3:
        return "Weak"
    if score <= 5:
        return "Medium"
    return "Strong"


def generate_password(length=16):
    """Make a random password containing every character type."""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if not check_strength(password)[1]:  # no tips left
            return password


def analyse():
    password = getpass.getpass("Enter a test password (hidden): ")
    score, tips = check_strength(password)
    try:
        leaks = breach_count(password)
    except OSError:
        leaks = None
        print("Could not check data leaks. Are you online?")

    print(f"\nScore:    [{'#' * score}{'-' * (7 - score)}] {score}/7")
    print("Strength:", rating(score, leaks))
    if leaks:
        print(f"Seen {leaks:,} times in leaks. Do not use it!")
    for tip in tips:
        print("Tip:", tip)


def main():
    while True:
        print("\n1. Check a password\n2. Generate a password\n3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            analyse()
        elif choice == "2":
            print("Generated:", generate_password())
        elif choice == "3":
            break
        else:
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
