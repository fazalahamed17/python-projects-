import random

# USING CLASS

class Dice:

    def roll(self):
        first=random.randint(1,6)
        second=random.randint(1,6)
        return first, second
    

dice=Dice()
print(dice.roll())


# USING LOOPS

while True:
    dice=input("rolling the dice (y/n): ").lower()
    if dice=="y":
        die1=random.randint(1,6)
        die2=random.randint(1,6)
        print(f"({die1},{die2})")
    elif dice=="n":
        print("Thanks for participating")
        break
    else:
        print("Give valid character like (y/n)")

