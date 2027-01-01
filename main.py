
# Password Strength Checker

print("==============================")
print("   PASSWORD STRENGTH CHECKER")
print("==============================")

password = input("Enter your password: ").strip()

# Password validation
if password == "":
    print("Password cannot be empty!")

else:
    score = 0

    # Check length
    if len(password) >= 8:
        score += 1

    # Check uppercase
    if any(ch.isupper() for ch in password):
        score += 1

    # Check lowercase
    if any(ch.islower() for ch in password):
        score += 1

    # Check number
    if any(ch.isdigit() for ch in password):
        score += 1

    # Check special character
    special = "@#$!%&*?"
    if any(ch in special for ch in password):
        score += 1

    print("\n------ RESULT ------")

    print("Password Score:", score, "/5")

    if score == 5:
        print("Password Strength: STRONG")

    elif score >= 3:
        print("Password Strength: MEDIUM")

    else:
        print("Password Strength: WEAK")

    print("--------------------")

