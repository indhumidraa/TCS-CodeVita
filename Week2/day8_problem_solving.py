# TCS CodeVita - Day 8
# Beginner Problem Solving

# 1. Check whether a number is even or odd
def even_or_odd(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"


# 2. Check whether a number is prime
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


# 3. Find the factorial
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# 4. Check palindrome
def is_palindrome(text):
    return text == text[::-1]


# 5. Find the second largest unique number
def second_largest(numbers):
    unique = sorted(set(numbers), reverse=True)

    if len(unique) < 2:
        return None

    return unique[1]


# 6. Find the sum of digits
def sum_of_digits(n):
    total = 0

    for digit in str(abs(n)):
        total += int(digit)

    return total


# 7. Fibonacci series
def fibonacci(n):
    series = []
    a, b = 0, 1

    for _ in range(n):
        series.append(a)
        a, b = b, a + b

    return series


# Test all problems
print("Even or Odd:", even_or_odd(15))
print("Prime Check:", is_prime(17))
print("Factorial:", factorial(5))
print("Palindrome:", is_palindrome("madam"))
print("Second Largest:", second_largest([10, 40, 20, 50, 30]))
print("Sum of Digits:", sum_of_digits(1234))
print("Fibonacci:", fibonacci(8))