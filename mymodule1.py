def greet(name):
    print("hello",name)
def add(a,b):
    return a+b   
def subtract(x,y):
    return x-y
def display(*num):
    for i in num:
     if i%2==0:
        print(i,"even")
     else:
        print(i,"odd")              