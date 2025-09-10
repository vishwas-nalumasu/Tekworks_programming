str=input("Enter the string")
c=s=d=0
for x in str:
    if x.isalpha():
        c=c+1
    elif x.isdigit():
        d=d+1
    else:
        s=s+1

print("character count",c)
print("digit count",d)
print("sepical character",s)