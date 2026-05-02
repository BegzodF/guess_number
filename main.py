from random import randint

secret_number = randint(1, 10)

guess = int(input("Guess the secret number (1-10): "))
while True:
    if guess == secret_number:
        print("✅ hahahah")
        break
    else:
        print("❌")