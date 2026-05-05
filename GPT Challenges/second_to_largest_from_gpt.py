#wrong
"""
numbers = [14, 7, 22, 3, 18, 11]
largest = numbers[0]
secondtolargest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
    
    if num < largest and num > numbers[0]:
        secondtolargest = num
"""

# right
numbers = [14, 7, 22, 3, 18, 11]

largest = numbers[0]
secondtolargest = numbers[0]

for num in numbers:
    if num > largest:
        secondtolargest = largest
        largest = num

    elif num > secondtolargest and num != largest:
        secondtolargest = num

print("Second largest:", secondtolargest)