#!/usr/bin/env python3
# Simple password strength checker - beginner friendly

import re

def check_password_strength(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    if not re.search(r"[^A-Za-z0-9]", password):
        return False
    return True

def main():
    pwd = input("Enter a password to check: ")
    if check_password_strength(pwd):
        print("✅ Strong password")
    else:
        print("❌ Weak password. Make sure it has:")
        print("   - at least 8 characters")
        print("   - uppercase and lowercase letters")
        print("   - at least one digit")
        print("   - at least one special character (like !,@,#,$)")

if __name__ == "__main__":
    main()
