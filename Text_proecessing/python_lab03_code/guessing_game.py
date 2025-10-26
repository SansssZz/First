
from random import randint

def guess(attempts,numrange):
    number = randint(1,numrange)
    print("Welcome! Can you guess my secret number?")
    i=0
    while i < attempts:
        guess = int(input("Enter your guess: "))
        i += 1
        if guess == number:
            print("You guessed it! My secret number was", number)
            break
        elif guess < number:
            print("Too low! Try again.")
            print(f"You still have {attempts - i} chances left.")
        else:
            print("Too high! Try again.")
            print(f"You still have {attempts - i} chances left.")
    else:
        print("Sorry, you've used all your attempts. My secret number was", number)

    # YOUR CODE GOES HERE!

    print("END-OF-GAME: thanks for playing!")

