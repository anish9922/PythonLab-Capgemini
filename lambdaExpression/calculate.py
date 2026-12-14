def calSquare(*numbers):
    for num in numbers:
        print("Square:", num ** 2)
        
calSquare(5, 10, 15)

print("--------------------------------------------------")
def calCube(*numbers):
    for num in numbers:
        print("Cube:", num ** 3)

calCube(5, 10, 15)