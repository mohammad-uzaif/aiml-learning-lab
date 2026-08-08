while True:
    user_input = input("Enter a number (or type 'quit' to exit):")

    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    try:
        n = int(user_input)

        if n > 0:
            print("Postive")
        elif n < 0:
            print("Negative")
        else:
            print("Zero (neither postive nor negative)")
    except ValueError:
        print("Invalid input! Please enter a valid number or 'quit'.")