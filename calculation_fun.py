def cal(op,a,b):
    if(op == '+'):
        print(a+b)
    elif(op == "-"):
        print(a-b)
    elif( op == "*"):
        print(a*b)
    else:
        print(a/b)

a = int(input("Enter the first no : "))
b = int(input("Enter the second no : "))
op = input("Enter the operator : ")

cal(op,a,b)
