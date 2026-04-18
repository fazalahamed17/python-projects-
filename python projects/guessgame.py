s_number = 7
guess_count = 0
guess_number = 3

while guess_count < guess_number:
    guess = int(input("Guess : "))
    guess_count += 1
    if guess == s_number:
        print("YOU WON!")
        break
else:
    print("SORRY You failed!")
