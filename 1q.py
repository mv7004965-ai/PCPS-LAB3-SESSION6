# write a python program to check whether a number is palindrome or not.
num = input("Enter a number: ")
if num == num[::-1]:
    print("palindrome")
else:
    print("not a palindrome")