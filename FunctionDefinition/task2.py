employees = {
    "Rahul": 50000,
    "Priya": 65000,
    "Amit": 75000,
    "Snehal": 55000
}

highest = max(employees, key=employees.get)

print("Highest Paid Employee:", highest)
print("Salary:", employees[highest])


# Using Lambda Function
employees = {
    "Rahul": 50000,
    "Priya": 65000,
    "Amit": 75000,
    "Snehal": 55000
}

highest = max(employees.items(), key=lambda x: x[1])

print("Highest Paid Employee:", highest[0])
print("Salary:", highest[1])