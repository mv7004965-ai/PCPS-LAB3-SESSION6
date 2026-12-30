 #Write a Python program to reverse the order of words in a sentence using split() and join() methods.
s = input("Enter a sentence: ")
words = s.split()
reverse = ' '.join(words[::-1])


print("Reversed sentence:", reverse)