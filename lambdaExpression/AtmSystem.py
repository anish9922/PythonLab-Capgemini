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