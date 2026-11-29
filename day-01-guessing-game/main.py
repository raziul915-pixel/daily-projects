import random

LEVELS = {"1": ("Easy", 10), "2": ("Medium", 50), "3": ("Hard", 100)}


def choose_level():
    """Ask the player to pick a difficulty and return its upper limit."""
    while True:
        choice = input("Pick a level: 1) Easy 2) Medium 3) Hard: ").strip()
        if choice in LEVELS:
            name, limit = LEVELS[choice]
            print(f"{name} selected. Guess a number from 1 to {limit}.")
            return limit
        print("Please enter 1, 2 or 3.")


def play():
    """Run one round of the game and return the number of attempts."""
    limit = choose_level()
    secret = random.randint(1, limit)
    attempts = 0

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("That's not a number. Try again.")
            continue

        if guess < 1 or guess > limit:
            print(f"Stay between 1 and {limit}.")
            continue

        attempts += 1
        if guess < secret:
            print("Higher!")
        elif guess > secret:
            print("Lower!")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            return attempts


def main():
    print("=== Number Guessing Game ===")
    while True:
        play()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
