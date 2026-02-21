k = 0 
n = int(input("Enter the total no to be printed in floyds triangle way : "))
for i in range(1,n+1) : 
    for j in range(1,i+1):
        print(k+1, end= " ")
        k+=1
    print()