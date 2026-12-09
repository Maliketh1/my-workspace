from random import randint
Computer_num = randint(1, 100)
heart = 6
while heart > 0:
    num2 = int(input())
    if num2 > Computer_num:
        print("Your num must be lower")
        heart -= 1
    elif num2 < Computer_num:
        print("Your num must increase")
        heart -= 1
    else:
        print("You guessed it!")
if heart == 0:
    print("your've ran outta hearts")
