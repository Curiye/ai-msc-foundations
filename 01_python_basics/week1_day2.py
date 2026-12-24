def manual_sum(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

def manual_max(numbers):
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    return largest

def filter_even(numbers):
    even = []
    for n in numbers:
        if n % 2 == 0:
            even.append(n)
    return even

print(manual_sum([10, 20, 30, 40]))
print(manual_sum([-5, 15, 0]))
print(manual_max([4, 19, 2, 35, 8]))
print(manual_max([-10, -3, -25]))
print(filter_even([1, 2, 3, 4, 5, 6, 7, 8]))