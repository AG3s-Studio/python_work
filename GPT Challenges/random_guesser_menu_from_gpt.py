import random

running = True
games_played = 0
guesses_remaining = 5
while running:

    print("----- MENU -----")
    print("1 - Play Game")
    print("2 - Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        print("Starting game...")
        secret = random.randint(1,10) # math.random in lua, generated random number
        print("thinking of a random number...")
        guesses = 0
        guess = int(input("Enter Your Guess: "))
        while guess != secret and guesses < 5:
            if guess < secret:
                print(f"{guess} is too low!", f"Guesses Remaining {guesses_remaining - 1}")
              
                guesses += 1
            elif guess > secret:
                print(f"{guess} is too high!", f"Guesses Remaining: {guesses_remaining - 1}")
                guesses += 1
                
              
            guess = int(input("Enter Your Guess: "))
        if guess == secret and guesses != 5:
            print(f"{guess} IS CORRECT!!!!!!!", f"Guesses: {guesses + 1}", f"Guesses remaining after game: {guesses_remaining}", f"Games Played: {games_played + 1}")
            guesses_remaining = 5
            games_played += 1
        else:
            print("You're out of guesses!", f"The number was {secret}.", f"Games Played: {games_played + 1}", f"Guesses Remaining: {guesses_remaining}")
            games_played += 1
            guesses_remaining = 5

    elif choice == "2":
        print("Goodbye!")
        print(f"Games Played: {games_played}")
        guesses_remaining = 5
        running = False