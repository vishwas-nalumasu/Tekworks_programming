list=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    x=int(input("Enter the elements:"))
    list.append(x)
count=0
c1=0
for i in range(n):
    if list[i]%2==0:
        count=count+1
    else:
        c1=c1+1
print("even count",count)
print("odd count",c1)