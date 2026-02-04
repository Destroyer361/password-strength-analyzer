
import string
import math

print("Password Strength Analyzer (Educational Tool)")

password = input("Enter password to analyze: ")
length = len(password)

charset = 0
if any(c.islower() for c in password):
    charset += 26
if any(c.isupper() for c in password):
    charset += 26
if any(c.isdigit() for c in password):
    charset += 10
if any(c in string.punctuation for c in password):
    charset += 32

if charset == 0:
    print("Invalid password")
    exit()

combinations = charset ** length
guesses_per_sec = 1_000_000
seconds = combinations / guesses_per_sec

print("\nAnalysis Result")
print("Length:", length)
print("Charset size:", charset)
print("Estimated crack time (seconds):", int(seconds))

if seconds < 60:
    print("Strength: WEAK")
elif seconds < 86400:
    print("Strength: MEDIUM")
else:
    print("Strength: STRONG")
