Num1 = int(input())
Num2 = int(input())
Num3 = int(input())

if Num1 > Num2 :
    if Num1 > Num3 :
        print("The first Num is the biggset")
    elif Num1 < Num3 :
        print("The third Num is the biggest")
    else :
        print("The first num and the third num are equal and bigger than second")
elif Num1 < Num2 :
    if Num2 > Num3 :
        print("The second Num is the biggset")
    elif Num2 < Num3 :
        print("The third Num is the biggest")
    else :
        print("The second num and the third num are equal and bigger than first")
else :
    if Num2 > Num3 :
        print("The second Num and first are equal and bigger than the third")
    elif Num2 < Num3 :
        print("The third Num is the biggest ")
    else :
        print("All are equal")