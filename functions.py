#parameters and arguments
def addition(a,b,c):
    print(f"sum of three numbers is {a+b+c}")
addition(12,12,12)   

#types of arguments/parameters
#1) positional arguments
def info(name,age,number,email):
    print(f"your name is {name}")
    print(f"your age is {age}")
    print(f"your number is {number}")
    print(f"your email is {email}")

#case 1:you have to provide age before name
# you have default/keyword arguments
info("harshitha",25,email="abcd@1234",number=7339128499)
#you cannot use any positional arguments after keyword arguments.

#case 2:you do not have the number of one student.
#here you can use default parameters
def info(name,age,email,number=none):
    print(f"your name is {name}")
    print(f"your age is {age}")
    print(f"your number is {number}")
    print(f"your email is {email}")
info("harsh",23,"harsh@gmail.com",123456789)    
#after default parameters you cannot write normal parameters
#stack memory
def hello1():
    hello2()
    print("hello1")
def hello2():
    hello3()
    print("hello2")
def hello3():
    hello4()
    print("hello3")    
def hello4():
    print("hello4") 
hello1()

#return keyword
def hello():
    return "how are you"
a=hello()
print(a)

#print numbers from 1 to 500.
#cannot use for/while loop.
def numbers(n):
    if n==501:
        return none
    print(n)
    numbers(n+1)
numbers(1)
    

