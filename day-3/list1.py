list=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    x=int(input("Enter the elements:"))
    list.append(x)
list1=[]
for i in range(n):
    if list[i]<0:
        list1.append(list[i])
print(list1)
