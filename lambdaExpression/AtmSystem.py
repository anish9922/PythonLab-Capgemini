balance = 10000
correct_pin = 1234

# Function 1: Validate PIN
def validate_pin():
    for i in range(3):
        pin = int(input("Enter ATM PIN: "))

        if pin == correct_pin:
            print("Login Successful")
            return True
        else:
            print("Incorrect PIN")
    
    print("Account Blocked")
    return False


# Function 2: Withdraw Money
def withdraw():
    global balance

    amount = int(input("Enter Withdrawal Amount: "))

    if amount <= 0:
        print("Invalid Amount")

    elif amount > balance:
        print("Insufficient Balance")

    else:
        balance = balance - amount
        print("Withdrawal Successful")


# Function 3: Check Balance
def check_balance():
    print("Available Balance:", balance)


# Main Program
if validate_pin():
    withdraw()
    check_balance()
    
    '''
    Concept	       |   Example
Normal function	   |   def add(a, b):
Default argument   |   def greet(name="Guest"):
Positional argument|   add(10, 20)
Keyword argument   |   add(a=10, b=20)
Variable arguments |   def total(*args):

Keyword variable   |
arguments	       |   def details(**kwargs):

Lambda	           |   lambda x: x * x
Global variable	   |   global balance
Multiple returns   |   return a, b

Function with list |
Function with      |   def find_even(numbers):

dictionary	       |   def process(data):

    '''
    