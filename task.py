numbers = [12, 45, 23, 67, 34]

largest = max(numbers)

print("Largest number:", largest)

text = "Artificial Intelligence"
vowels = "aeiou"

count = 0

for char in text.lower():
    if char in vowels:
        count += 1

print("Number of vowels:", count)

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = list(dict.fromkeys(numbers))

print("Original list:", numbers)
print("Without duplicates:", unique_numbers)

def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average

student_marks = [80, 90, 75, 85]

result = calculate_average(student_marks)

print("Average marks:", result)

numbers = [10, 20, 30, 40]

total = 0

for i in range(len(numbers) + 1):
    total += numbers[i]

print(total)