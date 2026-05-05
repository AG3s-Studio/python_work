# MY CODE (WRONG)
"""
numbers = [14, 7, 22, 3, 18, 11]
average = 0
total = 0
for num in numbers:
    total = total + num
average = total / len(numbers)
print("Largest number:", numbers[2])
print("Smallest number:", numbers[3])
print("average:", average)
"""
#Right code:
numbers = [14, 7, 22, 3, 18, 11]

total = 0
largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    total += num

    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

average = total / len(numbers)

print("Largest:", largest)
print("Smallest:", smallest)
print("Average:", average)