# syntax
# if condition:
#     if another_condition:
#         print_something
#     else:
#         print something
# else:
#     print something

# print("Welcome to the rollercoaster!")
# height = int(input("What is your height in cm? "))
#
# if height>=120:
#     print("You can ride the rollercoaster")
#     age = int(input("What is your age? "))
#     if age>18:
#         print("Please pay 12$")
#     else:
#         print("Please pay 7$")
# else:
#     print("Sorry you have to grow taller before you can ride")

# if/elif/else
# if condition1:
#     do A
# elif condition2:
#     do B
# else:
#     do C

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
if height>=120:
    print("Yes you can ride")
    age=int(input("what is your age"))
    if age<=12:
        print("please pay 5$")
    elif age>18:
        print("please pay 12$")
    else:
        print("please pay 7$")
else:
    print("Sorry you cant ride")