# imports the module called random that provides
# functions for generating pseudo-random numbers and
# performing random operations.
import random

# Stores the starting point inputted, into variable named "a".
a = int(input("Range from: "))

# Stores the stoping point inputted, into variable named "b".
b = int(input("Range to: "))

# Stores a random integer produced by random.randint(a, b), into
# variable named "secret".
secret = random.randint(a, b)

# Sets a starting point of the number of attempts made.
attempts = 0

# Loops as long as conditions are true.
while True:
    # The two lines below are statements inside the while loop.
    # The first line ensures that inputs loops after every guess.
    # The second line is an increment operation/ counter update tracking
    # how many guesses have been made.
    guess = int(input(f"Guess number between {a} and {b}:"))
    attempts += 1

    # The following lines are conditions and codes to execute when conditions
    # are True or False.
    if guess < secret and attempts < 7:
        print("Too low")
    elif guess > secret and attempts < 7:
        print("Too high")
    elif guess == secret and attempts < 7:
        print(f"Correct!, You got it on the {attempts} attempts!")
        break
    else:
        print(f"Wrong, {attempts} attempts!")
        break
