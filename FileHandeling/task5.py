# Using with open() 
# The recommended approach for file handling is to use with. 
# Syntax 
# with open("filename", "mode") as file: 
# statements 
with open("employee.txt", "w") as file: 
    file.write("Employee ID: 101\n") 
    file.write("Employee Name: Rahul\n")
    file.write("Rahul\n")
    file.write("Priya\n")
    file.write("Amit\n")
    file.write("Snehal\n")
