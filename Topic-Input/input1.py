# empName = input("Enter Employee Name: ")
# empLastName = input("Enter Your Last Nme: ")
# salary = int(input("Enter Your Salary: "))
# age = int(input("Enter Your Age: "))
# loc = input("Enter Your Location: ")

# print(empName)
# print(empLastName)
# print(salary)
# print(age)
# print(loc)

StudentName = input("Enter Student Name: ")
MathsMarks = int(input("Enter Your Maths Marks: "))
ScienceMarks = int(input("Enter Your Science Marks: "))
EnglishMarks = int(input("Enter Your English Marks: "))


TotalMarks = MathsMarks + ScienceMarks + EnglishMarks
Percentage = (TotalMarks / 300) * 100

print("Student Name:", StudentName)
print("Maths Marks:", MathsMarks)
print("Science Marks:", ScienceMarks)
print("English Marks:", EnglishMarks)
print("Total Marks:", TotalMarks)
print("Percentage:", Percentage)
