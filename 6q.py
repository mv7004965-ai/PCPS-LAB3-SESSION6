#Write a Python program to count the number of uppercase letters, lowercase letters, digits and special characters in a given string.
s = input("Enter a string: ")
upper = 0
lower = 0
digit = 0
special = 0

for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    else:
        special += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digit)
print("Special characters:", special)