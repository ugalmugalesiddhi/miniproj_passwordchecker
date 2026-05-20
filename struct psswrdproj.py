print("=" * 45)
print("      PASSWORD STRENGTH CHECKER SYSTEM")
print("=" * 45)

password = input("\nEnter your password: ")

# Checks
has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = any(not char.isalnum() for char in password)
has_length = len(password) >= 8

# Score system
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

# Percentage
percentage = (score / 5) * 100

# Strength logic
if score <= 2:
    strength = "WEAK"
elif score <= 4:
    strength = "MODERATE"
else:
    strength = "STRONG"

# Output section
print("\n" + "-" * 45)
print(" PASSWORD ANALYSIS REPORT")
print("-" * 45)

print("Length Valid        :", has_length)
print("Uppercase Present   :", has_upper)
print("Lowercase Present   :", has_lower)
print("Digit Present       :", has_digit)
print("Special Character   :", has_special)

print("\nScore               :", score, "/ 5")
print("Strength Percentage :", str(percentage) + "%")
print("Final Strength      :", strength)

# Suggestions
print("\nSuggestions:")

if not has_length:
    print("- Use at least 8 characters")

if not has_upper:
    print("- Add uppercase letters (A-Z)")

if not has_lower:
    print("- Add lowercase letters (a-z)")

if not has_digit:
    print("- Add numbers (0-9)")

if not has_special:
    print("- Add special characters (!@#$%)")

print("\n" + "=" * 45)
print("        END OF ANALYSIS")
print("=" * 45)
