str=input("Enter the string")
j=str[0]
c=0
for i in str:
    if i==j:
        c=c+1
        str.remove(i)
print(c)
