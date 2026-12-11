basic_salary = float(input("Enter your Basic salary: "))
yearsOfExperience = int(input("Enter Your Experience: "))
rating = int(input("Enter Your Performance Rating (1-5): "))
leaveDays = int(input("Enter your Unpaid LeaveDays: "))
EmpDept = input("Enter Your Department: ")

# HRA Calculation 
if basic_salary < 30000:
    hra = basic_salary * 0.15
elif basic_salary >= 30000 and basic_salary <= 60000:
    hra = basic_salary * 0.20
else:
    hra = basic_salary * 0.25
    
# Performance Bonus 
if yearsOfExperience >= 5 and rating >= 4:
    bonus = basic_salary * 0.20
elif yearsOfExperience >= 3 and rating >= 3:
    bonus = basic_salary * 0.10
else:
    bonus = basic_salary * 0.5
    
# Special Department Allowance 
if EmpDept.upper in ("IT", "Finance"):
    allowance = basic_salary + 3000
else:
    allowance = 0
    
# Leave Deduction
leaveDays = (basic_salary / 30) * leaveDays

# Gross Salary

gross_salary = basic_salary + hra + bonus + allowance

if gross_salary <=50000:
    tax =  0
elif gross_salary >=50001 and gross_salary<= 100000:
    tax = gross_salary * 0.10
else:
    tax = gross_salary * 0.20


# Output
print("\n----- Payroll Summary -----")
print("Basic Salary:", basic_salary)
print("HRA:", hra)
print("Bonus:", bonus)
print("Allowance:", allowance)
print("Leave Deduction:", leaveDays)
print("Gross Salary:", gross_salary)
print("Tax:", tax)

