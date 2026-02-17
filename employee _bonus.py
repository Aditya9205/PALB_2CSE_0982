service = int(input("enter service years : "))
salary = int(input("enterr the salary : "))

if service > 5  :
    if salary < 50000: 
        salary += salary*0.15
        print("bonus : "  , salary)
    else:
        salary += salary*0.1
        print("bonus : " , salary)
else: 
    print("no bonus")
6