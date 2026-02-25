def delete(n):
    lst.remove(n)
    print("Deleted index element:", n )
    print("Updated list:", lst)

lst = [1, 2, 3, 4, 5, 6]
print(lst)
n = int(input("Enter index value: "))

delete(n)