# Q20: Write a function to reverse a given string
def reverse_string(s):
    return s[::-1]

text = input("Enter a string: ")
print("Reversed string:", reverse_string(text))
