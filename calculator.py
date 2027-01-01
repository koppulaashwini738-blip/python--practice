def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if a==0 & b==0:
        return "cannot divisible"
    else:    
       return a/b  
def divmod(a,b):
    return a%b
def square(a):
    return a*a
def power(a,b):
    return(a**b)
def factorial(n):
    if n==0:
      return 1
    elif n==1:
      return 1
    else:
        return n*factorial(n-1)
