
# PASSWORD STRENGTH CHECKER

print("=" * 40)
print("     PASSWORD STRENGTH CHECKER")
print("=" * 40)

password = input("Enter your password: ").strip()

symbols = set("@#$!%&*?")
score = 0
tips = []

if password == "":
    print("Password cannot be empty!")

else:

    print("\n--- PASSWORD RULES ---")

    # Length
    if len(password) >= 8:
        print("Length: PASS")
        score += 20
    else:
        print("Length: FAIL")
        tips.append("Use at least 8 characters")

    # Uppercase
    if any(ch.isupper() for ch in password):
        print("Uppercase: PASS")
        score += 20
    else:
        print("Uppercase: FAIL")
        tips.append("Add uppercase letter")

    # Lowercase
    if any(ch.islower() for ch in password):
        print("Lowercase: PASS")
        score += 20
    else:
        print("Lowercase: FAIL")
        tips.append("Add lowercase letter")

    # Digits
    if any(ch.isdigit() for ch in password):
        print("Digits: PASS")
        score += 20
    else:
        print("Digits: FAIL")
        tips.append("Add a number")

    # Symbols
    if any(ch in symbols for ch in password):
        print("Symbols: PASS")
        score += 20
    else:
        print("Symbols: FAIL")
        tips.append("Add a special symbol")

    # Password Score
    print("\nPassword Score:", score, "/100")

    # Password Strength
    if score == 100:
        print("Password Strength: STRONG")
    elif score >= 60:
        print("Password Strength: MEDIUM")
    else:
        print("Password Strength: WEAK")

    # Improvement Tips
    print("\n--- IMPROVEMENT TIPS ---")

    if len(tips) == 0:
        print("Excellent! All rules are satisfied.")
    else:
        for tip in tips:
            print("-", tip)

print("\nThank you!")
