# TCS CodeVita - Day 7
# Functions and Reusable Modules

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Division by zero is not allowed"
    return a / b


def is_even(number):
    return number % 2 == 0


def factorial(number):
    if number < 0:
        return "Not defined for negative numbers"

    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


def reverse_string(text):
    return text[::-1]


def find_largest(numbers):
    return max(numbers)


# Main program
print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))

print("Is 8 Even?", is_even(8))
print("Factorial of 5:", factorial(5))
print("Reverse String:", reverse_string("Python"))
print("Largest Number:", find_largest([10, 50, 20, 40]))