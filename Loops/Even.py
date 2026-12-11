# num = 0 
# for num in range(1, 20):
#     if num % 2 == 0:
#         print(num, "is Even")
#     else:
#         print(num, "is ODD")

# USing While loop
# num = 1
# while num <=20:
#     if num % 2 == 0:
#         print(num, "is Even")
#     else:
#         print(num, "is Odd")
#     num +=1

print("Even Numbers")

for num in range(1, 20):
    if num % 2 == 0:
        print(num, "is Even")

print("Odd Numbers")

num = 1
while num < 20:
    if num % 2 != 0:
        print(num, "is Odd")
    num += 1
        