def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    special_characters = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"

    if any(char in special_characters for char in password):
        score += 1

    print("\nPassword Analysis")
    print("-" * 20)
    print(f"Length: {len(password)}")
    print(f"Score: {score}/5")

    if score <= 2:
        print("Strength: Weak 🔴")
    elif score <= 4:
        print("Strength: Medium 🟡")
    else:
        print("Strength: Strong 🟢")


password = input("Enter your password: ")
check_password_strength(password)