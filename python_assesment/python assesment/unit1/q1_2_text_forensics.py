# Text Forensics & Password Policy Auditor
import re
import string


def mask_token(word):
    """Mask emails (keep first 2 chars of local part) and phone numbers (keep last 4 digits)."""
    if "@" in word and "." in word[word.index("@"):]:
        local, domain = word.split("@", 1)
        return local[:2] + "*" * max(len(local) - 2, 1) + "@" + domain
    digits = "".join(c for c in word if c.isdigit())
    if len(digits) >= 10:
        return "*" * (len(word) - 4) + word[-4:]
    return word


def password_score(pw):
    rules = {
        "Length >= 10": len(pw) >= 10,
        "Has upper & lower case": any(c.isupper() for c in pw) and any(c.islower() for c in pw),
        "Has a digit": any(c.isdigit() for c in pw),
        "Has a symbol": any(c in string.punctuation for c in pw),
        "No spaces": " " not in pw,
    }
    return rules


text = input("Enter a paragraph: ").strip()
password = input("Enter a candidate password: ")

words = text.split()
clean_words = [w.strip(string.punctuation) for w in words]
sentences = [s for s in re.split(r"[.!?]+(?:\s|$)", text) if s.strip()]

print("\n========== TEXT REPORT ==========")
print("Word count     :", len(words))
print("Sentence count :", len(sentences))
print("Uppercase      :", sum(c.isupper() for c in text))
print("Lowercase      :", sum(c.islower() for c in text))
print("Digits         :", sum(c.isdigit() for c in text))
print("Spaces         :", text.count(" "))
print("Special symbols:", sum(c in string.punctuation for c in text))

palins = sorted({w.lower() for w in clean_words if len(w) > 1 and w.lower() == w.lower()[::-1]})
print("Palindrome words:", palins if palins else "None")
print("Reversed words  :", " ".join(w[::-1] for w in words))
print("Reversed text   :", text[::-1])
print("Masked preview  :", " ".join(mask_token(w) for w in words))

print("\n========== PASSWORD AUDIT ==========")
rules = password_score(password)
for rule, ok in rules.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {rule}")
score = sum(rules.values())
label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
print(f"Strength score: {score}/5 ({label})")
