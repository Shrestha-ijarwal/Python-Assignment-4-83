# Q25: Write a function to find the length of a string without using the len() function
def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count

text = input("Enter a string: ")
print("Length of string:", string_length(text))
