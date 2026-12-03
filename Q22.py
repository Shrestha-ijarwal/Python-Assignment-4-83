# Q22: Write a function to find the largest element in a list
def find_largest(lst):
    largest = lst[0]
    for item in lst[1:]:
        if item > largest:
            largest = item
    return largest

nums = [14, 67, 23, 89, 12]
print("List:", nums)
print("Largest element:", find_largest(nums))
