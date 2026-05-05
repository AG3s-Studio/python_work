import random

secret = random.randint(1,10) # math.random in lua, generated random number

print("thinking of a random number...")
guesses = 0
guess = int(input("Enter Your Guess: "))
while guess != secret and guesses < 5:
   
    if guess < secret:
         print(f"{guess} is too low!")
         guesses += 1
    elif guess > secret:
        print(f"{guess} is too high!")
        guesses += 1 
    guess = int(input("Enter Your Guess: "))
    

       
if guess == secret and guesses != 5:
     print(f"{guess} IS CORRECT!!!!!!!", f"Guesses: {guesses + 1}")
else: print("You're out of guesses!", f"The number was {secret}.")