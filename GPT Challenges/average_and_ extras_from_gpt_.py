numbers = [10, 20, 30, 40, 50]
average = 0
total = 0
for num in numbers:
    total = total + num

print(f"Total: {total}")
average = total/len(numbers)
print("Average:", total/len(numbers))
numsaboveavg = 0
for num in numbers:
    if num > average:
        numsaboveavg += 1
print(f"Numbers Above Average: {numsaboveavg}")
