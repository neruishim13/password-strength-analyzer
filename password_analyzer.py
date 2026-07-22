print("===== Password Strength Analyzer =====")

password = input("Enter a password: ")

score = 0


if len(password) >= 12:
    print("✓ Password is at least 12 characters long.")
    score += 1
else:
    print("✗ Password should be at least 12 characters long.")


has_upper = False
for char in password:
    if char.isupper():
        has_upper = True

if has_upper:
    print("✓ Contains an uppercase letter.")
    score += 1
else:
    print("✗ Missing an uppercase letter.")


has_lower = False
for char in password:
    if char.islower():
        has_lower = True

if has_lower:
    print("✓ Contains a lowercase letter.")
    score += 1
else:
    print("✗ Missing a lowercase letter.")

# Check for numbers
has_number = False
for char in password:
    if char.isdigit():
        has_number = True

if has_number:
    print("✓ Contains a number.")
    score += 1
else:
    print("✗ Missing a number.")


special_characters = "!@#$%^&*()-_=+[]{}|;:',.<>?/"

has_special = False
for char in password:
    if char in special_characters:
        has_special = True

if has_special:
    print("✓ Contains a special character.")
    score += 1
else:
    print("✗ Missing a special character.")


print("\nPassword Score:", score, "/5")


if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")


print("\nSuggestions:")
if len(password) < 12:
    print("- Make your password longer.")
if not has_upper:
    print("- Add at least one uppercase letter.")
if not has_lower:
    print("- Add at least one lowercase letter.")
if not has_number:
    print("- Add at least one number.")
if not has_special:
    print("- Add at least one special character.")

if score == 5:
    print("- Great job! Your password meets all the recommended requirements.")