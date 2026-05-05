numbers = [4, 7, 10, 3, 9, 12, 5]
Odd = 0
Even = 0

for num in numbers:
    if num % 2 == 0:
        Even += 1
    elif num % 2 != 0:
        Odd += 1

print(f"Even Numbers: {Even}")
print(f"Odd Numbers: {Odd}")