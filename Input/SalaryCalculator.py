# employeeName = input("Enter Employee Name: ")
# empID = int(input("Enter Employee ID: "))
# basic_salary = float(input("Enter Employee Salary: "))
# bonus_percentage = float(input("Enter Bonus Percentage: "))
# bonus_amount = basic_salary  + bonus_percentage / 100
# total_salary =  basic_salary + bonus_amount

# if total_salary > 50000 :
#     print("Greater than 50000")
# else :
#     print("Not Greater than 50000")
    
# print("Employee Name: " + employeeName)
# print("Employee ID: " + empID)
# print("Basic Salary: " + basic_salary)
# print("Bonus Percentage: " + bonus_percentage)
# print("Bonus Amount: " + bonus_amount)
# print("Total Salary: " + total_salary)

# Employee Salary Calculator

EmpName = input("Enter Employee Name: ")
emp_id = input("Enter Employee ID: ")
basic_salary = float(input("Enter Basic Salary: "))
bonus_percentage = float(input("Enter Bonus Percentage: "))

# Calculate bonus amount
bonus_amount = (basic_salary * bonus_percentage) / 100

# Calculate total salary
total_salary = basic_salary + bonus_amount

# Check salary condition
if total_salary > 50000:
    status = "Greater than ₹50,000"
else:
    status = "₹50,000 or less"

# Display employee details
print("\n--- Employee Details ---")
print(f"Employee Name   : {EmpName}")
print(f"Employee ID     : {emp_id}")
print(f"Basic Salary    : ₹{basic_salary}")
print(f"Bonus Percentage: {bonus_percentage}%")
print(f"Bonus Amount    : ₹{bonus_amount:.2f}")
print(f"Total Salary    : ₹{total_salary:.2f}")
print(f"Salary Status   : {status}")