# TCS CodeVita - Day 6
# Arrays, Strings and Basic Collections

# 1. List (similar to an array)
numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)

numbers.append(60)
print("After Adding:", numbers)

numbers.remove(30)
print("After Removing:", numbers)

print("First Element:", numbers[0])
print("Length:", len(numbers))

# 2. Find maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# 3. String operations
name = "codevita programming"

print("\nOriginal String:", name)
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Length:", len(name))
print("Reversed:", name[::-1])

# 4. Count vowels
vowels = "aeiou"
count = 0

for char in name.lower():
    if char in vowels:
        count += 1

print("Vowel Count:", count)

# 5. Tuple
departments = ("IT", "CSE", "ECE", "AIML")

print("\nDepartments:", departments)
print("First Department:", departments[0])

# 6. Dictionary
student = {
    "id": 101,
    "name": "Arun",
    "department": "IT",
    "marks": 85
}

print("\nStudent Details:")
for key, value in student.items():
    print(key, ":", value)

# 7. Set (unique values)
values = [10, 20, 20, 30, 30, 40]
unique_values = set(values)

print("\nOriginal Values:", values)
print("Unique Values:", unique_values)