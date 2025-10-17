# if condition1:
#     do A
# if condition2:
#     do B
# if condition3:
#     do C

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill=0
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill=5
        print(f"Child ticket is ${bill}.")
    elif age <= 18:
        bill=7
        print(f"Youth ticket is  ${bill}.")
    else:
        print("Adult ticket is $12.")
    want_photo=input("Do you want to have a photo type y for Yes and n for No: ")
    if want_photo=="y":
        bill+=3

    print(f"your final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
