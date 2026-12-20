# A two digit mini calculator program


def add (a,b) :
    sum = a+b
    print(sum)

def sub (a,b) :
    sub = a-b
    print(sub)

def product(a,b) :
    product = a*b
    print(product)

def division(a,b) :
    if (b==0) :
        print("Indefinite")
    else :
        print(a/b)

a = float(input(" Enter 1st number :"))
b = float(input(" Enter 2nd number :"))

user_input = str(input("What operation do you need : "))
if (user_input == '+') :
    add(a,b)
elif (user_input =='-') :
    sub(a,b)
elif (user_input =='*') :
    product(a,b)
elif (user_input =='/'):
    division(a,b)
else :
    print("Operation not defined")