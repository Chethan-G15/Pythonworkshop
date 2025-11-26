def userInput():
    first_input=int(input("Enter the first number: "))
    second_input=int(input("Enter the second number: "))
    return first_input,second_input

# print(userInput())

def add(a=0,b=0):
    return a+b
def subtract(a=0,b=0):
    return a-b
def multiply(a=0,b=0):
    return a*b
def divide(a=0,b=1):
    return a/b
print("welcome to JNNCE")
while True:
    print("Select the chooice:\n1.Add\n2.Subtract\n3.Multiply\n4.Divide")
    choose=int(input("Enter your choice:"))
    if choose==1:
        x,y=userInput()
        print(add(x,y))
        break
    elif choose==2:
        x,y=userInput()
        print(subtract(x,y))
        break
    elif choose==3:
        x,y=userInput()
        print(multiply(x,y))
        break
    elif choose==4:
        x,y=userInput()
        print(divide(x,y))
        break
    else:
        break
