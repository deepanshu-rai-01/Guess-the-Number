import random

# Random number generate
number = random.randint(1, 100)
attempts = 0

print("=" * 40)
print("      GUESS THE NUMBER GAME")
print("=" * 40)
print("I have selected a number between 1 and 100.")
print("Try to guess it!\n")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("Too Low! Try Again.\n")

        elif guess > number:
            print("Too High! Try Again.\n")

        else:
            print("\n🎉 Congratulations!")
            print(f"You guessed the correct number in {attempts} attempts.")
            break

    except ValueError:
        print("Please enter a valid number.\n")

print("\nThank you for playing Guess the Number Game!")
