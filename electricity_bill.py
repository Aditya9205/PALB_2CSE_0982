unit = int(input("enter the units : "))
if unit <= 100 : 
    bill = 100*3
elif unit <= 200: 
    bill = 100*3
    bill += (unit-100)*5 
else: 
    bill = 100*3
    bill+= 100*5
    bill += (unit -200)*7
print(bill)