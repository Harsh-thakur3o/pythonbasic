#Q1.print sun,differences,product  ,and quotioen 
''''n1=int(input("enter the number"))
n2=int(input("enter the number"))
print(n1+n2)
print(n1-n2)
print(n1%n2)'''

#Q2.given a=15 and b=4
''''a=5
b=4
print(a//b)
print(a%b)
print(a**b)'''

#Q3.shopkeeper
''''sellspen=15
sellsbook=40
toatalcost=3*sellspen+2*sellsbook
print("totalcost")'''

#Q4.average of 5 number
''''n=1,2,3,4,5
m=sum(n)/len(n)
print(m)'''

#Q5.ask for number from the user and print
''''n=int(input("enter the number"))
print(n**2)
print(n**3)
print(n**0.5)'''

#Q7.CAR
''''distance=120
time=3
averagetime=distance/time
print(averagetime)'''

#Q8.simple intrest
''''p=int(input("enter the number"))
r=int(input("enter the number"))
t=int(input("enter the number"))
print((p*r*t)/100)'''

#Q9.rounded quotient
''''a=2.5
b=3.5
print(a//b)'''

#COMPARISION OPERATOR

#Q1.equality check
''''a=int(input("enter the  number"))
b=int(input("enter the number"))
if a==b:
    print("number is equal")
else:
    print("not equal")'''

#Q2.greater checking in two number
''''a=int(input("enter the number"))
b=int(input("enter the number"))
if a>b:
    print(a is "greater number")
else:
    print(b is "greater number")'''

#Q3.marks checking fail pass
''''a=int(input("enter the number"))
if a>=40:
    print("pass")
else:
    print("fail")'''

#Q4.voting eligibility
''''age=int(input("enter the age"))
if age>=18:
    print("eligibile for voting")
else:
    print("not eligible for voting")'''

#Q5.even or odd
''''num=int(input("enter the number"))
if num%2==0:
    print("number is even")
else:
    print("not a even number")'''

#Q6.number range checking
''''num=int(input("enter the number"))
if num>10 and num<50:
    print("number")
else:
    print("not between them")'''

#Q7.leap year check
''''year=int(input("enter the year"))
if year%4==0:
   print("year is leap year")
elif year%400==0:
   print("year is leap year")
elif year%100==0:
   print("year is not leap year")
else:
   print("year is not leap year")'''

#ASSINMENT OPERATOR

#Q1.basic assignment
''''n=10
print(n)'''

#Q2.add and assign
''''n=int(input("enter the number"))
result=n+5
print(result)'''

#LOOPS

#Q1.print the number
''''for i in range(1,11):
    print(i)'''

#Q2.sum of the number
''''count=0
for i in range(0,11):
    count=count+i
    print(count)'''

#Q3. factorial of the number
''''num=int(input("enter the number"))
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
    print(factorial)'''

#Q4.reverse of the number
''''num=int(input("enter the number"))
result=0
while num>0:
   d=num%10
   result=result*10+d
   num=num//10
   print(result)'''

#Q5.enen number (for loop with range)
''''for i in range(1,50):
    if i%2==0:
        print("even number",i)
    else:
        print("odd number")'''

#Q6.fibonacii
''''n = int(input("Enter the number of terms: "))
a, b = 0, 1
print("Fibonacci Series:", end=" ")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b'''

# LIST SLICING

'''list=[2,3,5,6,7]
p=l[:1]
print(p)
q=l[-1:]
print(q)
print(len(l))
print(sum(l))
s=sum(l)/len(l)
print(s)'''
 

'''l=["a","b","c","d"]
l.append("e")
print(l)
l.insert(1,"z")
print(l)
l.remove("z")
print(l)
l.pop(4)
print(l)'''

''''l=[2,2,3,2,3,4,4,4,4]
k=l.count(2)
print(k)'''

#TUPLE AND SET

'''t=(1,2,3,4,5)
print(t[0])
print(t[4])
print(len(t))'''
'''l=("a","b","c","d")
for i in l:
    print(i)'''
'''l=(1,2,3,4,5)
if len(l):
    print(len(l))
else:
    print("not")'''
'''t=("a","b","c")
f=("d","e","g")
h=(t+f)
print(h)'''
'''t=(1,2,3,1,2,3)
k=t.count(1)
print(k)'''
'''t=(1,2,3,4,5,6,7,8,9,10)
t.index(4,1)
print(t)'''

#Set
''''n={"b","r","g","y","p"}
for i in n:
    print(i)'''

''''a={1,2,3,4}
a.add(5)
print(a)'''



#Q 1
''''student=[
    {"name":"Amit","age":20},
    {"name":"Neha","age":20},
    {"name":"Rahul","age":20},
]
print(student[1]["name"])
for i in student:
    print(i)
student.append({"name":"Priya","age":21})
print(student)
for  student in student:
    if student["name"]=="Rahul":
        student["age"]=19
        print(student)

student.remove()'''

#function
#Q1
''''def func(str):
    return str
str=func("hello,world")
print(str)'''

#Q2
''''def func(name):
    return name
name=func("hello<harsh thakur")
print(name)'''

#Q3
''''def func(a,b):
    return a+b
print(func(2,3))'''

#Q4 squere root of the number
''''def func(n):
    return n**2
print(func(9))'''

#6 greater number
''''def func(a,b):
    if a>b:
        return 1
    else:
        -1
print(func(6,3))'''

#7 average
''''def func(list):
    n=len(list)
    for i in list:
        return i%(n)
list=[1,2,3,4]
print(func(list))'''

#8 count vovel in string
''''def func(str):
    count=0
    vovel=["a","e","i","o","u","A","E","I","O","U"]
    for x in str:
        if str==vovel:
            count=count+1
            return count
str="ShyhjjDGA"
print(func(str))'''

#file handling
#Q.open student.text in read mode and print its content
''''with open("file.text","r") as file:
    content=file.read()
    print(content)'''

#Q read only the file line of the file
''''with open("file.text","r")as file:
    content=file.readline()'''

#Q loop through the file and each line separately
''''with open("file.text","r")as file:
    for i in file:
        content=i
        print(content)'''

#Q5.count the number of students in the file
''''with open("file.txt", "r") as file:
    # Count non-empty lines
    line_count = sum(1 for line in file if line.strip())

print("Number of students:", line_count)'''




































































