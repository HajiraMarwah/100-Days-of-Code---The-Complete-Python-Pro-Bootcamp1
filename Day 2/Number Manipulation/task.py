bmi = 84 / 1.65 ** 2
print(bmi) # 30
print(int(bmi)) # 31
print(round(bmi)) # 30.8
print(round(bmi,2)) # 30.85

#Assignment operator
score=0
# User score a  point
score+=0
score-=0
# score/=0


#fstrings(insert a variable/expression in string)
print("your score is= ",str(score)) # your score is=  0

name="hajira"
age=28
is_winning=True
print(f"your name is {name} and age is {age} and are you winning {is_winning}")