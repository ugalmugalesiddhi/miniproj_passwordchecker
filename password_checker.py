print("===================================")
print("   PASSWORD STRENGTH CHECKER")
print("===================================\n")

password = input("Enter your password: ")

has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = any(not char.isalnum() for char in password)
has_length = len(password) >= 8

score = 0

if has_length:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print("\n--- RESULT ---")
print("Length OK:", has_length)
print("Uppercase:", has_upper)
print("Lowercase:", has_lower)
print("Digit:", has_digit)
print("Special Char:", has_special)

print("\nPassword Strength:", strength)

print("\nTip: Use 8+ chars with mix of letters, numbers & symbols.")