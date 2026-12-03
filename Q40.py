# Q40: Demonstrate how local variables behave when two different functions use the same name
def func_one():
    value = "From func_one"
    print(value)

def func_two():
    value = "From func_two"
    print(value)

func_one()
func_two()
