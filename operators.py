#arithmetic operators:(7 types)works on number datatypes(int,float,complex).
# +,-,*,/(GIVES FLOAT VALUE),//(ROUNDS OFF VALUE),%(gives remainder),**(power)
a=12
b=45
print(a+b)
print(12+45)
print(5**2)
#arithmetic operator+assignment operator = shorthand operator:(+=,-=,*=,/=,//=,%=,**=)
a=10
a=a+12
print(a)
#a=a+12 can be written as a+=12(used to reassign value of 'a' by adding 12 to it.)
#string uses + operator to concatenate two strings.
#string uses * operator to repeat a string.
a="hello"
b=" world"
print(a+b)
print(a*5)


#comparison and logical operators: (RESULT IS IN BOOLEAN VALUE(TRUE/FALSE)
#comparison operators: ==, !=, <, >, <=, >= 
#logical operators(used along with comparison operators): and, or, not 
#and(returns true only if all conditions are true),or(returns true even if any one condition is true)
a=10
b=20
print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)
print(a and b)
print(a or b)
print(not a)
print(12==12 and 12<10)