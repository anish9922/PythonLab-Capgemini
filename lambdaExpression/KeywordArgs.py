def employee_details(**details):
    for key, value in details.items():
        print(key, ":", value)

employee_details(
    name="Rahul",
    age=25,
    department="IT",
    salary=50000
)

# **kwargs accepts multiple named arguments and stores them in a dictionary.