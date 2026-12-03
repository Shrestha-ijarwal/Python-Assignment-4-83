# Q34: Write a function that accepts a string and returns uppercase and lowercase counts
def count_case(text):
    upper = sum(1 for ch in text if ch.isupper())
    lower = sum(1 for ch in text if ch.islower())
    return upper, lower

sample = "Python Programming 2026"
u, l = count_case(sample)
print(f"String: '{sample}'")
print("Uppercase:", u, "Lowercase:", l)
