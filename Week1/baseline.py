# TCS CodeVita - Week 1
# Programming Baseline Assessment

print("TCS CodeVita - Programming Baseline Assessment")

# Problem 1: Sum of digits
n = 5832
temp = n
total = 0

while temp > 0:
    total += temp % 10
    temp //= 10

print("\n1. Sum of digits of", n, "=", total)

# Problem 2: Prime number
num = 29
is_prime = True

if num < 2:
    is_prime = False
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

print("\n2. Is", num, "prime?", is_prime)

# Problem 3: Factorial
num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("\n3. Factorial of", num, "=", fact)

# Problem 4: Reverse a number
num = 4729
temp = num
reverse = 0

while temp > 0:
    reverse = reverse * 10 + temp % 10
    temp //= 10

print("\n4. Reverse of", num, "=", reverse)

# Problem 5: Find the second largest distinct element
numbers = [12, 45, 23, 67, 45, 89, 67]

unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print("\n5. Second largest element =", unique_numbers[-2])
else:
    print("\n5. Second largest element not available")
