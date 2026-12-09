from random import randint 
computer_num = randint(1, 100)
guess_limit = int(input("how many tries you want ? : " ))

while guess_limit > 0 :
    player_guess = int(input("OK , what is your guess ? : " ))
    if player_guess == computer_num :
        print("You guessed it !")
    elif player_guess > computer_num :
        print("Your num mus decrease . ") 
        guess_limit -= 1  
    elif player_guess < computer_num :
        print("Your num must increase . ")
        guess_limit -= 1

        

