# employeeName, Department, Salary , age, location, isActive

empName = "Anish"
dept = "IT"
salary = 50000
age = 30
location = "New York"
isActive = True

print("Employee Name:", empName)
print("Department:", dept)
print("Salary:", salary)
print("Age:", age)
print("Location:", location)
print("Is Active:", isActive)

empLastName = "Shukla"
fullName = empName + " " + empLastName
print("Full Name:", fullName)

isExperience = 2
if isExperience >=2 :
    print(fullName, "is eligible for new project.")
else:
    print(fullName, "is not eligible for new project.")