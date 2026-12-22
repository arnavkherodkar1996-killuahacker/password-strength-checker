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
if any(c.isupper() for c in password):
    score += 1
if any(not c.isalnum() for c in password):
    score += 1
print("Score:", score)
if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")