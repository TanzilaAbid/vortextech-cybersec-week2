"""
password_checker.py

A simple password strength evaluator for VortexTech Cyber Security Internship - Week 2.

Checks a password for:
  - Minimum length
  - Character variety (uppercase, lowercase, digits, special characters)
  - Whether it's one of the most common (easily guessed) passwords

Assigns a rating: Weak, Medium, or Strong, with specific feedback.
"""

import string

# A small list of extremely common passwords (real attackers try these first)
COMMON_PASSWORDS = {
    "123456", "password", "123456789", "12345678", "12345",
    "qwerty", "abc123", "111111", "123123", "password1",
    "admin", "letmein", "welcome", "iloveyou", "monkey",
}

SPECIAL_CHARACTERS = set(string.punctuation)  # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~


def check_password_strength(password: str) -> dict:
    """
    Evaluates a password and returns a dictionary with:
      - rating: 'Weak', 'Medium', or 'Strong'
      - feedback: list of suggestions to improve it
      - checks_passed: how many individual checks it passed
    """
    feedback = []

    # 1. Common password check (instant fail, regardless of anything else)
    if password.lower() in COMMON_PASSWORDS:
        return {
            "rating": "Weak",
            "feedback": ["This is one of the most commonly used passwords in the world. "
                         "It would be guessed almost instantly. Choose something unique."],
            "checks_passed": 0,
        }

    # 2. Individual checks
    has_length = len(password) >= 8
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in SPECIAL_CHARACTERS for c in password)

    checks = [has_length, has_upper, has_lower, has_digit, has_special]
    checks_passed = sum(checks)

    # 3. Build feedback for anything missing
    if not has_length:
        feedback.append("Make it at least 8 characters long.")
    if not has_upper:
        feedback.append("Add an uppercase letter (A-Z).")
    if not has_lower:
        feedback.append("Add a lowercase letter (a-z).")
    if not has_digit:
        feedback.append("Add a number (0-9).")
    if not has_special:
        feedback.append("Add a special character (e.g. ! @ # $ %).")

    # Bonus: reward extra length
    if len(password) >= 12:
        checks_passed += 1

    # 4. Assign rating based on how many checks passed
    if checks_passed <= 2:
        rating = "Weak"
    elif checks_passed <= 4:
        rating = "Medium"
    else:
        rating = "Strong"

    if not feedback:
        feedback.append("Great password! No obvious weaknesses found.")

    return {
        "rating": rating,
        "feedback": feedback,
        "checks_passed": checks_passed,
    }


def main():
    print("=== Password Strength Checker ===")
    print("Type a password to check its strength, or 'quit' to exit.\n")

    while True:
        password = input("Enter password: ")
        if password.lower() == "quit":
            print("Goodbye!")
            break

        result = check_password_strength(password)
        print(f"\nRating: {result['rating']}")
        print("Feedback:")
        for tip in result["feedback"]:
            print(f"  - {tip}")
        print()


if __name__ == "__main__":
    # --- Example test cases (uncomment to run automatically instead of interactive mode) ---
    # test_passwords = ["123456", "password", "Abcdefg1", "Str0ng!Pass2024", "hello"]
    # for pw in test_passwords:
    #     result = check_password_strength(pw)
    #     print(f"{pw!r:20} -> {result['rating']} | {result['feedback']}")

    main()
