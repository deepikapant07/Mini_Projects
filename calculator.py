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
while True:
    a=int(input("Enter first number"))
    b=int(input("Enter second number"))    
    x=calculator(a,b)
    print(x)
    asking_user=input("Wether you want to continue or not say yes(y) and No(n)")
    if asking_user.lower() in ['y', 'yes']:
        continue
    else:
        break

