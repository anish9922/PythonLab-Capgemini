# def Sum(a, b):
#     result = a + b
#     print(result)
    
# Sum(10, 20)



'''
Remember:
Parameter: A variable inside the function definition.
Return: Sends a result back to the function caller.
No explicit return: The function returns None automatically.
'''
# 1
def square():
    num = 5
    print("Square:", num * num)
square()
    
# 2
def cube(num):
    print("Cube:", num ** 3)
cube(5)
    
# 3
def circle():
    radius = 5
    return 3.14 * radius ** 2
print("Area of Circle:", circle())


# # 4
# def circle(radius):
#     return 3.14 * radius ** 2
# print("Area of Circle:", circle(5))
