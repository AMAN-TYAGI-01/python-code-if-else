n=int(input("enter any number"))
if n%2==0:
    print("even number")

else:
    print("odd number")



# postive negative zero

num=int(input("enter any number"))

if num>0:
    print("positive  number")

elif num<0:
    print("negative number")

else:
    print("zero")


# age

age = int(input("Enter age: "))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")



# largest number

a=int(input("enter first number: "))
b=int(input("enter second number: "))
c=int(input("enter third number: "))

if a>b and a>c:
    print("A is largest")

elif b>a and b>c:
    print("B is largest")

elif a==b==c:
    print("all number is equals")

else:
    print("C is largest")


marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


year = int(input("Enter year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not Leap Year")
