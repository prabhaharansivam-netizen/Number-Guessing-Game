import random
print("Guess the number!!")
guess = int(input("Enter a number:"))
comp_guess = random.randint(1,50)
if guess > comp_guess:
    print("Too high!!")
elif guess == comp_guess:
    print("You're correct!!!")
else:
    print("Too low!!")


