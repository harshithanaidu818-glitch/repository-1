#3 Main datatypes in python:
#1)numbers: a)int:3 b)float:fraction means 12/3,decimal means 3.13 c)complex:3j
#2)string 
#3)boolean
#a=12
# b=12.3
# c=12/3
# d=3j
# e="harshitha"
# f=True
# #print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))
# print(type(f))


#String indexing:for accessing a particular character/letter in the string.
#1) positive indexing:indexing starts from 0 to  n-1 from starting of  the word.
#2) negative indexing:indexing starts from -1 to -n from the end of the word.
#a="NATURE"
#print(a[0],a[-1])


#String slicing:for extracting a part of the string.
#syntax:a[start:stop(stop value is (index value-1)for reverse index and (index value+1)for positive index):step]
#default step value is 1 and start value is 0 so no need to specify it.
#a="Sheriyans coding"
#print(a[0:9:1])
#print(a[::])
# a="hello i am a data scientist"
# print(a[:5:],a[-14:-10],a[-9:],a[:27],a[13:17])
#you can change string values(can overwrite or reassign) but cannot change/replace string characters using indexes.
# c="hello"
# c="brother"
# print(c)
#you cannot print numbers in reverse order using indexes or string slicing.
#problem for printing any number in reverse order:
#no int(input()) because string slicing can only be performed on strings so we are not specifying int.
#.strip() is used so that when the input has any spaces it ignores that(so that indexing is not effected)
a=input("enter a number:").strip()
print(a[::-1])
#to reverse negative nos too:
a=input().strip()
if a.startswith("-"):
    print(-int(a[1:][::-1]))
else:    
    print(int(a[::-1]))
#@@ IF U WANT A PARTICULAR LETTER JUST ENTER ITS INDEX POSITION NOT INDEX+1.    


#formatted string:opens only one string to write everything.
age=12
name="harshitha"
print("hello my age is",age,"my name is",name)
print(f"hello my age is {age},my name is {name}")
#escape sequence:using special characters inside a string for moving it to next line.
#\n for next line,\t for 5 spaces,\b for backspace(removes a letter),\r for carriage return
#Raw string:using r before the string to ignore escape sequence(prints the special character too).
print(f"hello\bworld")
print(r"hello\bworld")

#type conversion:converting one datatype to another datatype.
#a)int(),b)float(),c)complex(),d)str(),e)bool()
a="23"
a=float(a)
print(type(a))
#23 was under quotes(string) now datatype changed to float.
#you cannot convert string to int if it has any special characters or letters in it.
a=0
print(bool(a))
#a=0 is false because its a falsy value.
#falsy values:0,0.0,"",[],(),{},false,none,set().
#others are truthy values.


#input statement ways:
a=input("what is your name:")
print(f"my name is {a}")



