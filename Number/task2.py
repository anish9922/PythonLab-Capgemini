EmployeeName = " rAHUL shARMA " 
Email= "Rahul.Sharma@Company.com" 
Department =  "python development" 
Skills = "Python,Java,SQL,React" 
Description = "Python is popular. Python is easy." 

print("After strip():", EmployeeName.strip())

print("Uppercase:", EmployeeName.strip().upper())

print("Lowercase:", EmployeeName.strip().lower())

print("Title Case:", EmployeeName.strip().title())

print("Department:", Department.capitalize())

print("Updated Skills:", Skills.replace("Updated Skills:""java","JavaScript"))

print("Position of Python:", Description.find("Python"))

print("Count of Python:", Description.count("Python"))

print("Skills List:", Skills.split(","))

print("Joined Skills:", " | ".join(Skills.split(",")))

print("Starts with rahul:", Email.lower().startswith("rahul"))

print("Ends with .com:", Email.endswith(".com"))