# Challenge 1
numbers = [3, 15, 8, 22, 11, 4, 19]
count = 0 
for i in range(len(numbers)):
    if i > 10:
        count += 1
# i know i can use for num in numbers , i just wanna practice indexing a bit
print("Numbers greater than 10:", count)


# Challenge 2
total = 0
numbers = [5, 12, 7, 20, 3, 8]
for num in numbers:
    if num % 2 == 0:
        total = total + num

print("Total of even numbers:", total)


# Challenge 3
numbers = [6, 10, 15, 22, 9, 13, 3]

for num in numbers:
    if num % 3 == 0:
        print(num, "Is Divisible by 3")