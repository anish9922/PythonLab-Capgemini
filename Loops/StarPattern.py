# for i in range(1, 6):
#     for j in range(i):
#         print("*", end="  ")
#     print()
    
# Outer loop → controls the number of rows.
# Inner loop → controls how many * are printed in each row.
# end="" → keeps printing on the same line.
# print() → moves to the next line.

# Pyramid

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    print("*" * (2 * i - 1))