from random import randint

secret_number = randint(1, 10)

guess = int(input("Guess the secret number (1-10): "))

if guess == secret_number:
    print("Congratulations! You guessed the secret number!")
else:
    print(f"Sorry, the secret number was {secret_number}. Better luck next time!")   