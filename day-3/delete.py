list=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    x=int(input("Enter the elements:"))
    list.append(x)

d=int(input("Enter the position of element to be deleted"))
list.pop(d)
print(list)