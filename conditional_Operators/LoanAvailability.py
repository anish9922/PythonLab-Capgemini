# Loan Eligibility Checker

age = int(input("Enter Age: "))
salary = float(input("Enter Monthly Salary: "))
credit_score = int(input("Enter Credit Score: "))

if age >= 21 and age <= 60 and salary >= 30000 and credit_score >= 700:
    print("Loan Approved")
else:
    print("Loan Rejected")