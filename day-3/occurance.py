str=input("Enter the string")
c=input("Enter a character to serach")
c1=0
for i in str:
    if i==c:
        c1=c1+1
if c1>0:
    print("character occurance:",c1)
else:
    print("not found")

