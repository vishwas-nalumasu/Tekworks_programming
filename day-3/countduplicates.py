list=[]
n=int(input("Enter the number of elements"))
for i in range(n):
    x=input("Enter the elements")
    list.append(x)
c=0
for i in range(n):
    for j in range(i+1,n):
        if list[i]==list[j]:
            c=c+1
print(c)