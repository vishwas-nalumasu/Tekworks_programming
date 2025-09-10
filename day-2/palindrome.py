def palindrome(n):
    r=0
    sum=0
    temp=n
    while(n>0):
        r=n%10
        sum=(sum*10)+r
        n=n//10
    return sum==temp

palindrome(150)
for i in range(150):
    if(palindrome(i)):
        print(i)
