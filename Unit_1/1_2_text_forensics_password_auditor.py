"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.2 - Text Forensics & Password Policy Auditor
"""

import re
import string


def mask_email(match):
    email = match.group(0)
    local, domain = email.split("@", 1)
    visible = local[:1] if local else ""
    return visible + "*" * max(3, len(local) - 1) + "@" + domain


def mask_phone(match):
    digits = re.sub(r"\D", "", match.group(0))
    return "*" * max(0, len(digits) - 4) + digits[-4:]


def analyze_text(paragraph):
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = re.findall(r"[^.!?]+[.!?]+|[^.!?]+$", paragraph.strip()) if paragraph.strip() else []
    letters = [char for char in paragraph if char.isalpha()]
    breakdown = {
        "uppercase": sum(char.isupper() for char in paragraph),
        "lowercase": sum(char.islower() for char in paragraph),
        "digits": sum(char.isdigit() for char in paragraph),
        "special_symbols": sum(not char.isalnum() and not char.isspace() for char in paragraph),
        "spaces": sum(char.isspace() for char in paragraph),
        "total_characters": len(paragraph),
        "alphabetic_characters": len(letters),
    }
    palindrome_words = [word for word in words if len(word) > 1 and word.casefold() == word[::-1].casefold()]
    reversed_words = [word[::-1] for word in words]

    masked = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", mask_email, paragraph)
    masked = re.sub(r"(?<!\w)(?:\+?\d[\d ()-]{7,}\d)(?!\w)", mask_phone, masked)
    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "breakdown": breakdown,
        "palindrome_words": palindrome_words,
        "reversed_words": reversed_words,
        "masked_preview": masked,
    }


def evaluate_password(password):
    checks = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase letters": any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
        "Contains at least one digit": any(ch.isdigit() for ch in password),
        "Contains at least one symbol": any(ch in string.punctuation for ch in password),
        "Contains no spaces": not any(ch.isspace() for ch in password),
    }
    score = sum(checks.values())
    return checks, score


def main():
    print("========== TEXT FORENSICS & PASSWORD AUDITOR ==========")
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")

    report = analyze_text(paragraph)
    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", report["word_count"])
    print("Sentence count:", report["sentence_count"])
    for label, count in report["breakdown"].items():
        print(f"{label.replace('_', ' ').title()}: {count}")
    print("Palindrome words:", report["palindrome_words"] or "None")
    print("Reversed words:", " ".join(report["reversed_words"]))
    print("Masked preview:", report["masked_preview"])

    checks, score = evaluate_password(password)
    print("\n--- PASSWORD POLICY REPORT ---")
    for rule, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} - {rule}")
    print(f"Password strength: {score}/5")
    if score == 5:
        print("Assessment: Strong")
    elif score >= 3:
        print("Assessment: Moderate")
    else:
        print("Assessment: Weak")


if __name__ == "__main__":
    main()
