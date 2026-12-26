#list:
#syntax:
l=[ 12,12,14,15,26,37,40]
print(l)

#features of list:
#1) heterogenous nature:
#(it can store anykind of datatype at the same time)
a= [12,13.4,"hello",True,{12}]
print(a)
#1)a) ordered:
a=[10,20,30,40,50]
print(a[0])
print(a[0:3])
j=a[0:3]
#1)b) mutable(can change values inside it):
a=[10,20,3,40,50]
a[2]=30
#1)c) duplicates(can store duplicates):
a=[12,12,12,12,12]

#list traversing:
# method (1) traversing over elements:
a=[10,20,30,40,50]
for i in a:
    print(i)
#method (2) iterating over index:
for i in range(len(a)):
    print(f"{i}->{a[i]}")

#list methods  
# append():adds an element at the end of the list.
a=[10,20,30,40]
a.append(50)
print(a)
# copy():creates a copy of the list.
b=a.copy()
b[0]=1000
print(a)
#count():counts the number of occurrences of an element in the list.
a=[10,20,30,40,50,60,10,10,10,10,10,10]
print(a.count(10))
#extend():extends list by adding elements from another list(or iterable objects like list,tuple,string,set,dictionary).
a=[10,20,30,40]
a.extend("hello")
print(a)
#index():returns the index of the first occurrence of an element in the list.
a=[10,20,30,40,10]
print(a.index(10))
#insert():insert object before index.
a=[10,20,30,40]
print(a.insert(2,100))
#pop():removes and returns the last element of the list.
a=[10,20,30,40]
print(a.pop())
print(a)
#remove():removes the first occurrence of an element from the list.
a=[10,20,30,40]
a.remove(40)
print(a)
#reverse():reverses the elements of the list in place.
#sort():sorts the elements of the list in ascending order by default.
a=[100,400,12,40]
a.sort(reverse=True)
print(a)

#reverse traversing without reverse():
a=[100,400,12,40]
for i in range(len(a)-1,-1,-1):
    print(a[i])
#reverse traversing without reverse():
a=[100,400,12,40]
b=[]
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
print(b)

# solving palindrome:
a=[20,10,30,40,10,20]
b=[]
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
if a==b:
    print("palindrome")
else:
    print("not palindrome")

    
a=[10,20,30,30,20,10]
v=len(a)-1
for i in range(len(a)//2):
    if a[i]==a[v]:
        v=v-1
    else:
        print("not palindrome")
        break
else:
    print("palindrome")
