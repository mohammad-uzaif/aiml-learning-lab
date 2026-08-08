def number_guessing_game():
    # Predefined secret number directly in the code
    secret_number = 42

    while True:
        # Ask the user for a guess
        guess = int(input("Guess the secret number: "))

        # Check conditions
        if guess > secret_number:
            print("Too high")
        elif guess < secret_number:
            print("Too low")
        else:
            print("Correct!")
            break  # Exit loop when the guess matches


# Run the game
number_guessing_game()