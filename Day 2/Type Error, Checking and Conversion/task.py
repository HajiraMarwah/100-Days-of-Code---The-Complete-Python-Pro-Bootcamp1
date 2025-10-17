# TypeError: object of type 'int' has no len()
# len(12345)


len("12345")

# Type-checking
print(type("hello"))
print(type(123))
print(type(123.45))
print(type(True))

# Type-conversion
# string to integer for number gives number
print(int("123")+int("456"))  #579
# print(int("abc")+int("123")) #valueError


# print("Number of letters in your name: " + len(input("Enter your name")))

name=input("Enter your name")
print(name)
length=len(name)
print(type(length)) #int so int to str
print("Number of letters in your name: " +str(length))