# Reading Files Using Loops 
# Loops are frequently used to process files line by line. 
 
# Example: Display Every Line 
# employees.txt contains: 
# Rahul 
# Priya 
# Amit 
# Snehal 

with open("employee.txt", "r") as file: 
    for line in file: 
        print(line.strip()) 
