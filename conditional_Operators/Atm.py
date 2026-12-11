pin = int(input("Enter your pin: "))
balance = float(input("Enter your balance: "))


if pin == 1234:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        print("Withdrawal Successful")
    else:
        print("Insufficient Balance")
else:
    print("Wrong PIN")