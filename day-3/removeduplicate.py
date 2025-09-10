list=[]
n=int(input("Enter the number of elements"))
for i in range(n):
    x=input("Enter the elements")
    list.append(x)
c=[]
for i in list:
    if i not in c:
        c.append(i)
print(c)