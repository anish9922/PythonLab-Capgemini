def find_even(numbers):
    even = []

    for num in numbers:
        if num % 2 == 0:
            even.append(num)

    return even


def find_odd(numbers):
    odd = []

    for num in numbers:
        if num % 2 != 0:
            odd.append(num)

    return odd


numbers = [10, 15, 20, 25, 30]

print("Even Numbers:", find_even(numbers))
print("Odd Numbers:", find_odd(numbers))