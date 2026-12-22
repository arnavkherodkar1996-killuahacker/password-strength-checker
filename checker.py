password = input("Enter a test password:")
score = 0
if len(password) >= 12:
    score += 2
elif len(password) >= 8:
    score += 1
else:
    print("Tip: use at least 8 characters.")
if any(c.isdigit() for c in password):
    score += 1
else:
    print("Tip: add a number.")
if any(c.isupper() for c in password):
    score += 1
else:
    print("Tip: add a capital letter.")
if any(not c.isalnum() for c in password):
    score += 1
else:
    print("Tip: add a symbol.")
