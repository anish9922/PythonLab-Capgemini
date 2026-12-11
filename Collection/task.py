numbers = [10, 15, 20, 25, 30, 35, 20,15] 

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
        
print("Even Numbers: ", even)
print("Odd Numbers: ", odd)

duplicateElement = list(set(numbers))
print("Unique Number: ", duplicateElement)

duplicateElement.sort()
print("Second Largest Number: ", duplicateElement[-2])

for num in duplicateElement:
    print(num, " : ", numbers.count(num))