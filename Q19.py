# Q19: Write a function to check whether a string is a palindrome
def is_palindrome(s):
    cleaned = s.lower()
    return cleaned == cleaned[::-1]

text = input("Enter a string: ")
print(f"'{text}' is palindrome? {is_palindrome(text)}")
