import math
def manual_log2(n):
    if n <= 0:
        return "Undefined for Zero or Negative numbers"
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count
    
print(manual_log2(32))
print(manual_log2(1))
print(manual_log2(0))

print("Xaqiijinta Qawaaniinta Logarithm.")
print(math.log2(8*4))
print(math.log2(8) + math.log2(4))
print(math.log(1))
print(math.log(math.e))
