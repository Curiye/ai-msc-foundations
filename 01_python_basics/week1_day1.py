def classify_score(score):
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 50:
        return "C"
    return "F"

def safe_divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def add_bonus(current_points, bonus):
    return current_points + bonus

s_score= float(input("How much your score equals? "))
print(classify_score(s_score))

print(safe_divide(20, 0))
print(safe_divide(14, 4))

points = 10
print("Before: ", points)
points = add_bonus(points, 15)
print("After: ", points)