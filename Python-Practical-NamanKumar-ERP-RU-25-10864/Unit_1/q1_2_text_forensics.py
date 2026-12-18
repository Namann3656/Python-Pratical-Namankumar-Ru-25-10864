# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re

text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = text.split()
sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]

upper = sum(1 for c in text if c.isupper())
lower = sum(1 for c in text if c.islower())
digits = sum(1 for c in text if c.isdigit())
spaces = sum(1 for c in text if c.isspace())
special = len(text) - (upper + lower + digits + spaces)

clean_words = [w.strip(".,!?;:\"'").lower() for w in words]
palindromes = [w for w in clean_words if len(w) > 1 and w == w[::-1]]
reversed_words = [w[::-1] for w in words]

masked = re.sub(r'(\w{2})\w+(@\w+\.\w+)', r'\1***\2', text)
masked = re.sub(r'\b\d{6}(\d{4})\b', r'******\1', masked)

print("\n--- Text Forensics Report ---")
print(f"Words: {len(words)} | Sentences: {len(sentences)}")
print(f"Uppercase: {upper}, Lowercase: {lower}, Digits: {digits}, Spaces: {spaces}, Special: {special}")
print("Palindrome words:", palindromes)
print("Reversed words:", " ".join(reversed_words))
print("Masked preview:", masked)

rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed case (upper & lower)": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains digit": any(c.isdigit() for c in password),
    "Contains symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": not any(c.isspace() for c in password),
}

score = sum(rules.values())
print("\n--- Password Audit ---")
for rule, passed in rules.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
print(f"Strength Score: {score}/5")
