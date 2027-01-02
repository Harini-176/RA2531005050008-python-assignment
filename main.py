
print("=" * 45)
print("       PASSWORD STRENGTH CHECKER")
print("=" * 45)


password = input("\nEnter your password: ").strip()


symbols = set("@#$!%&*?")
score = 0


results = []
tips = []

if password == "":
    print("\nPassword cannot be empty!")

else:

   
    if len(password) >= 8:
        score += 20
        results.append("Length: PASS")
    else:
        results.append("Length: FAIL")
        tips.append("Use at least 8 characters.")

 
    if any(ch.isupper() for ch in password):
        score += 20
        results.append("Uppercase: PASS")
    else:
        results.append("Uppercase: FAIL")
        tips.append("Add an uppercase letter (A-Z).")

    
    if any(ch.islower() for ch in password):
        score += 20
        results.append("Lowercase: PASS")
    else:
        results.append("Lowercase: FAIL")
        tips.append("Add a lowercase letter (a-z).")

    
    if any(ch.isdigit() for ch in password):
        score += 20
        results.append("Digit: PASS")
    else:
        results.append("Digit: FAIL")
        tips.append("Add a number (0-9).")

    
    if any(ch in symbols for ch in password):
        score += 20
        results.append("Symbol: PASS")
    else:
        results.append("Symbol: FAIL")
        tips.append("Add a special symbol (@, #, $, !).")

    
    print("\n" + "=" * 35)
    print("       PASSWORD ANALYSIS")
    print("=" * 35)

    for result in results:
        print(result)

    print("\nPassword Score:", score, "/100")

  
    if score == 100:
        print("Password Strength: STRONG")

    elif score >= 60:
        print("Password Strength: MEDIUM")

    else:
        print("Password Strength: WEAK")

    
    print("\n" + "=" * 35)
    print("       IMPROVEMENT TIPS")
    print("=" * 35)

    if len(tips) == 0:
        print("Excellent! All basic rules are satisfied.")

    else:
        for tip in tips:
            print("-", tip)

print("\nThank you for using Password Checker!")
print("=" * 45)
