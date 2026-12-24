def my_power(base, exp):
    if exp >= 0:
        result = 1
        for _ in range(exp):
            result = base * result
        return result
    return 1 / my_power(base, -exp)

print(my_power(7, 0))
print(my_power(-2, 5))
print(my_power(-3, 4))