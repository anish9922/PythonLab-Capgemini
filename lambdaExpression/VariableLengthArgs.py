def calculate_total(*numbers):
    total = 0

    for num in numbers:
        total += num

    return total

print(calculate_total(10, 20))
print(calculate_total(10, 20, 30))
print(calculate_total(5, 10, 15, 20))

# *args accepts multiple positional arguments and stores them in a tuple.