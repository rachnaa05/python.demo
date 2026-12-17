def factorial(n):
    if n<0:
        return None
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

def simple_interest(principal, time, rate=5.0):
    return(principal*time*rate)/100

square=lambda x: x*x

n=int(input("enter a number for factorial:"))
fact=factorial(n)

if fact is None:
    print("factorial is not defined for negative numbers:")
else:
    print("factorial=",fact)

p=float(input("enter principal amount:"))
t=float(input("enter time in years:"))
print("simple interest (default rate 5%)=", simple_interest(p,t))

x=float(input("enter a number to find its square:"))
print("square=", square(x))

#mymath.py

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        return"division by zero is not allowed"
    return a/b

#use_mymath.py
import mymath

a=float(input("enter first number:"))
b=float(input("enter second number"))

print("addition=", mymath.add(a,b))
print("subtraction=",mymath.subtract(a,b))
print("multiplication=", mymath.multiply(a,b))
print("division=", mymath.divide(a,b))
