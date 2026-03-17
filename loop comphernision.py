#list comprehension

a=["codegnan","python","course"]
#["CODEGNAN","PYTHON","COURSE"]
#print(a.upper())
'''b=str(a)
print(b.upper())'''

'''for i in a:
    print((i.upper(),end=" "))'''

#syntax
'''#a=[expr for var in collection/range]
b=[i.upper() for iin a]
print(b)'''
'''
a=["vij","hyd","viz"]
b=[i.title() for i in a]
print(b)'''

'''a=[2,4,5,6,8,12,13]
b=[x*x for x in a]
print(b)'''

'''a=[2,4,5,6,8,12,13]
b=[x**2 for x in a]
print(b)'''

'''a=[2,4,5,6,8,12,13]
b=[pow(x,2) for x in a]
print(b)'''
'''
if range(16):
 a=[a%2==0 for a in range(16)]
if range==16:
  print(a)#error'''

'''a = [i for i in range(16) if 1%2 == 0]
print(a)'''

'''
fruits=["apple","banana","mango","kiwi","berry","grape"]
b=[i for i in fruits if "a" not in i]
print(b)'''

#no-elif usage in list comprehension

#if-else usage in list comprehension
'''
a=[i*i if i%2==0 else i*5 for i in range(21)]
print(a)'''

'''
a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(5)]
print(c) '''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
print(c)'''


#max,min,sum
'''
print(max(1,2,3,4,56,67,8))
print(min(1,2,34,5,67,3456))
#print(sum(1,2,3,4) error
a=2,3,4,5,67,7
print(sum(a))'''

'''     
a=[2,3,4,5,67,7]
print(sum(a))'''

'''a=input("enter the total no of students")
s1=int(input("enter the s1 marks"))
s2=int(input("enter the s2 marks"))
s3=int(input("enter the s3 marks"))
s4=int(input("enter the s4 marks"))
s5=int(input("enter the s5 marks"))
print("no of students",a)
print("marks display...........")
print("s1 marks",s1)
print("s2 marks",s2)
print("s3marks",s3)
print("s4 marks",s4)
print("s5 marks",s5)

total=s1+s2+s3+s4+s5
averaga=(s1+s2+s3+s4+s5)/5
print("total marks",total)
print(" total average",averaga)
heghest=max(s1,s2,s3,s4,s5)
lowest=min(s1,s2,s3,s4,s5)
print("heghest",heghest)
print("lowest",lowest)'''
'''
a = int(input("Enter marks1: "))
b = int(input("Enter marks2: "))
c = int(input("Enter marks3: "))

highest = max(a, b, c)
lowest = min(a, b, c)
total=a+b+c
average=(a+b+c)/3
print("Highest:", highest)
print("Lowest:", lowest)
print("Total",total)
print("Average",average)'''

marks=[]
for i in range(3):
 m=int(input(f"enter the marks {i+1}"))
 marks.append(m)
 average=append/3
heighest=max(marks)
lowest=min(marks)
print("heighest",heighest)
print("lowest",lowest)
        








