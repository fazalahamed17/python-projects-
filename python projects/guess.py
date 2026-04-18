import random

# def guess(x):
#     random_number=random.randint(1,x)
#     guess=0
#     while guess !=random_number:
#         guess=int(input(f"Guess a number between 1 and {x}:"))
#         if guess < random_number:
#             print("sorry,guess again. Too low.")
#         elif guess > random_number:
#             print("sorry,guess again.Too high.")

#     print(f"Yay,congrats. You have guessed the number {random_number} correctly!!")

# guess(20)



random_num=random.randint(1,100)

while True:
    try:
        user_input=int(input("Guess the number 1 to 100: "))
        if user_input>random_num:
            print("TOO HIGH")
        elif user_input<random_num:
            print("TOO LOW")
        else:
            print("CNGRAGULATION YOU WON")
            break
    except:
        print("INVALID NUMBER ")
