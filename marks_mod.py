# User-defined module for student marks calculation
def total_marks(marks):
    return sum(marks)

def average_marks(marks):
    return sum(marks) / len(marks) if marks else 0

def grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    return "F"
