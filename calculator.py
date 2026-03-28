def calculator(a,b):
    #select operator 
    r= input("Enter operator (+, -, *, /): ")
    if r=='+':
        return a+b
    elif r=='-':
        return a-b
    elif r=='*':
        return a*b
    elif r=='/':
        if b == 0:
            return "Cannot divide by zero"
        return a/b
        
    else:
        return "Invalid operator"
a=int(input("Enter first number"))
b=int(input("Enter second number"))    
x=calculator(a,b)
print(x)
