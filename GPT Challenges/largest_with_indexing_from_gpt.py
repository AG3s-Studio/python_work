numbers = [6, 14, 3, 22, 9, 18]
largest = numbers[0]
smallest = numbers[0]
for i in range(0,len(numbers), 1):
    if numbers[i] > largest:
        largest = numbers[i]
    elif numbers[i] < smallest:
        smallest = numbers[i]

print(f"Largest Number: {largest}")
print(f"Smallest Number: {smallest}")
