print("Hello Python World")

message = "Hello Python World!"
print(message)

numbers = [1,2,3,4,5,6,7,8,9]
print(numbers[0])
count = 0
for num in numbers:
    if num >= 1:
        count = count + 1
        print("Number Greater than 1: ", num)
       
print("Count:", count)