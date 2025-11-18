import random

print("Welcome to the Number Guesing Game:")

secrete_number = random.randint(1,10)
attempts = 0

while True :
    guess = input("Gues number between 1 and 10:")

    if not guess.isdigit():
        print("enter a valid  number")
        continue

    guess = int(guess)
    attempts +=1

    if guess == secrete_number:
        print("corret you geuse rite {attempts} tries")
        break
    elif guess < secrete_number:
        print("Too low try again")
    else: 
        print("Too high Try agin ")
