#when you know how many times to repeat:for loop
#when you know when to stop:while loop
#to print numbers from 10-40:(same like indexing you should take stop value+1)
# for i in range(10,41):
#     print(i)
# #print from -10 to 20:
# for i in range(-10,21): 
#     print(i)  
#34 to 5:if direction is straight then stop value+1,if ulta then stop value-1.
# for i in range(34,4,-1):
#     print(i)
#5 table till 50:  
# for i in range(5,51,5):
#     print(i)
#for any table:
# n=int(input("tell which number's table do you want: "))
# for i in range(n,(n*10)+1,n):
#     print(i) 

#loops for string:
#for printing whole string:
# s="hello"
# for i in s:
#     print(i)
#using range for a part of a string:
#not len(s)+1 because len() counts already from 1 only not 0.
# s="hello"
# for i in range(0,len(s),1):
#     print(s[i])

#practice:
n=int(input("how many times you want to print:"))
s="hello"
for i in range(3):
    print(s)
