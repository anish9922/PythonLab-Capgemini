# correct_pin = 12345
# attempt = 3

# while attempt < 3:
#     pin = int(input("Enter ATM PIN: "))

#     if pin == correct_pin:
#         print("Login Successful")
#         break
#     else:
#         attempt +=1
#         print("Incorrect PIN")
        
# if attempt == 3:
#     print("Account Blocked")
    
    # Using For Loop
correct_pin = 1234

for attempt in range(3):
    pin = int(input("Enter ATM PIN: "))

    if pin == correct_pin:
        print("Login Successful")
        break
    else:
        print("Incorrect PIN")

if pin != correct_pin:
    print("Account Blocked")