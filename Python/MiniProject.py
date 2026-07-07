secret_number = 9
while True:
    guess = int(input("Guessing a number from (1-10): "))
    if guess == secret_number:
        print("You win")
        break
    elif guess < secret_number:
        print("Too Low! Try again.")
    else:
        print("Too High! Try again.")    