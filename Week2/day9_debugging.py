# TCS CodeVita - Day 9
# Debugging Practice

# Problem 1: Incorrect comparison
def check_age(age):
    if age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"


# Problem 2: Incorrect loop range
def print_numbers():
    for i in range(1, 6):
        print(i)


# Problem 3: Incorrect list indexing
def get_last_element(numbers):
    return numbers[-1]


# Problem 4: Incorrect division
def safe_division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# Problem 5: Incorrect accumulation
def calculate_sum(numbers):
    total = 0

    for number in numbers:
        total += number

    return total


# Problem 6: Incorrect string comparison
def check_password(password):
    if password == "python123":
        return "Access Granted"
    return "Access Denied"


# Test corrected programs
print("Age Check:", check_age(20))

print("\nNumbers:")
print_numbers()

print("\nLast Element:", get_last_element([10, 20, 30]))

print("Division:", safe_division(20, 5))

print("Sum:", calculate_sum([10, 20, 30]))

print("Password:", check_password("python123"))