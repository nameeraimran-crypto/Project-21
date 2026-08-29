import random # Importinig module
playing = True
number = str(random.randint(0,9)) #random in - bulit function

print("I will gereate a number from 0 to 9, and you have to guess the number one - digit at a time")
print("The gaame ends when you get 1 hero!")
#iterirate  loop till the codition is true
while playing:
    guess = input("Give your best guess! \n")
    if number == guess:
        print("You win the game")
        print("The number was", number)
        break

    else:
        print("Your guess isn't quite right, try again. \n")