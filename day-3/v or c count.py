str=input("Enter the string")
c=s=0
vowels=['a','e','i','o','u']
for x in str:
    if x in vowels:
        c=c+1
    else:
        s=s+1
print("vowels count",c)
print("consonants count",s)