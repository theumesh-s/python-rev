import random 

attempts = 7

def rules():
    print(f"\nWelcome to Number Guess game: \n\
    Choose a number between 1 to 100.\n\
    You have 7 attempts.")

def playgame(number, attempt=1):
    if attempt > attempts:
        print(f"\nGame Over!\n\
              The correct number was: {number}")
        return

    guess = input(f"Attempt {attempt}/7 - Enter your guess: ")
    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a valid number.\n")
        return playgame(number, attempt)

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.\n")
        return playgame(number, attempt)

    check_guess = lambda x, y: "correct" if x == y else (
        "low" if x < y else "high"
    )

    result = check_guess(guess, number)

    if result == "correct":
        print("\nCongratulations! You guessed the correct number!")
        print("You guessed it in", attempt, "attempt(s).")
        return

    if result == "low":
        print("Too Low! Try a higher number.\n")
    else:
        print("Too High! Try a lower number.\n")

    playgame(number, attempt + 1)

rules()

random_number = random.randint(1, 100)

playgame(random_number)