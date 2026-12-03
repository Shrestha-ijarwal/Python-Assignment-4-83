# Q49: Use a user-defined module for student marks calculation
import marks_mod

marks = [85, 78, 92, 88, 90]
total = marks_mod.total_marks(marks)
avg = marks_mod.average_marks(marks)
grd = marks_mod.grade(avg)

print("Marks:", marks)
print("Total:", total)
print("Average:", avg)
print("Grade:", grd)
