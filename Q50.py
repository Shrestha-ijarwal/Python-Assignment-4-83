# Q50: Import functions from two modules inside a simple user-defined package
from mypackage.math_ops import add, multiply
from mypackage.string_ops import to_upper, reverse_str

print("Package math_ops.add(4, 5):", add(4, 5))
print("Package math_ops.multiply(4, 5):", multiply(4, 5))
print("Package string_ops.to_upper('python'):", to_upper("python"))
print("Package string_ops.reverse_str('python'):", reverse_str("python"))
