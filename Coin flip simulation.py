#Coin flip simulation

import random

print(" ") # To create a space between the title and the input
num_flips = int(input("Enter the number of flips: "))
print(" ") # To create a space

number_flips = 0 

while number_flips < num_flips:
    number = random.randint(1, 2) # Randomly generates a number between 1 and 2
    if number == 1:
        print("Heads")
    elif number == 2:
        print("Tails")

    number_flips += 1

print(" ") # To create a space