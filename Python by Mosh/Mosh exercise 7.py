weight = input("please enter your weight : ")
unit = input("is it kilogram(kg) or pound(lbs) ? : ")
if unit == "kg" or "kilogram" :
    weight_in_the_other_unit = float(weight) * 2.2
elif unit == "lbs" or "pound" :
    weight_in_the_other_unit = float(weight) * 0.45
print(f"here is your weight in the other unit : {weight_in_the_other_unit}")
