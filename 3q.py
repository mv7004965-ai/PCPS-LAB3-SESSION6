# Write a pyhton program to count the total number of characters in a given string.
s = input("Enter a string: ")
count = 0

for ch in s:
    count += 1

print("Total number of characters:", count)