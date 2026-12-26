#if else statement:used to control the flow of the program.
# age=int(input("enter your age:"))
# if age>=18:
#     print("you are eligible to vote")
# else:
#     print("you are not eligible to vote")\
# #if you dont want to write anything in if or else block then you can use pass keyword.

# age=int(input("enter your age:"))    
# if age>=18:
#     pass
# else:
#     print("you are not eligible to vote")

# #ternary operator:used to write if else statement in one line.
# age=int(input("enter your age:"))
# print("you are eligible to vote") if age>=18 else print("you are not eligible to vote")

# #elif statement:used to write multiple if else statements.
# money=int(input("enter your money:"))
# if money==10:
#     print("i will eat lil bites")
# elif money==20:    
#     print("i will eat coffee bar")
# elif money==35:
#     print("i will eat brownie ice cream")   
# else:
#     print("i will eat cake")  

# #find greatest btw 3 numbers:
# a=34
# b=67
# c=12
# if a>b and a>c:
#     print("a is the greatest")
# elif b>a and b>c:
#     print("b is the greatest")      
# else:
#     print("c is the greatest")

# #practice:
# a=int(input("enter the first number:"))
# b=int(input("enter your second number:"))
# if a>b:
#     print(f"number {a} is greater than {b}")
# elif b>a:
#     print(f"number {b} is greater than {a}")    
# else:
#     print("both numbers are equal")    

# #2)check gender and greet.
# gender=input("mention your gender in character(m,f):")    
# if gender=="m" or gender=="M":
#     print("hello sir")
# elif gender=="f" or gender=="F":
#     print("hello ma'am")    

# #3)check if a number is even or odd:
# a=int(input("enter the number:"))
# if a%2==0:
#     print("the number is even")

#4)greatest of 3 and equality conditions:
a=int(input("enter the first number: ")) 
b=int(input("enter the second number: "))
c=int(input("enter the third number: "))
if a>b and a>c:
    print(f"{a} greater")
elif b>c and b>a:
    print(f"{b} greater")  
elif a==b or b==c or c==a:
    print("any two numbers are equal") 
elif a==b and b==c:
    print("all numbers are equal") 
else:
    print(f"{c} is greater")  

#leap checker:years divisible by four are leap,nut 1900 is not a leap year.
#to check century years(100 se divisible) we have to check if its divisible by 400.
#in short century years,divisible by 400 are leap and normal years divisible by 4 are leap.
year=int(input("enter the year:"))   
if year%100==0 and year%400==0:
    print("its a leap year")   
elif year%100!=0 and year%4==0:
    print("its a leap year")
else:
    print("its not a leap year")

#shop discount calculator:
bill=int(input("enter your bill amount:"))    
if bill>=1000 and bill<=4999:
    print(f"you get 10% discount,your final amount is {(bill*90)/100}")
elif bill>=5000:
    print(f"you get 30% discount,your final amount is {(bill*70)/100}")  
else:
    print("sorry no discount")  

 #vowel or consonant checking using in:
a=input("enter your alphabet:")   
if a in "aeiouAEIOU":
    print("its a vowel") 
else:
    print("its a consonant")    

    

         


            