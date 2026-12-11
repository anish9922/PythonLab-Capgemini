num = int(input("Enter a number: "))

# 2.	Checks whether it is positive, negative, or zero. 
if num > 0:
    print("Number is positive")
elif num < 0:
    print("Number is negative")
    
# 3.	Checks whether it is even or odd. 
if num %2 ==0:
    print("Even number")
else:
    print("Odd number")
    
# 4.	Calculates its square and cube. 
num1 = num * num
print(num1)

num2 = num * num * num
print(num2)