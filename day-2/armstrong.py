def armstrong(n):
    r=0
    sum=0
    temp=n
    while(n>0):
        r=n%10
        sum=(sum)+(r*r*r)
        n=n//10
    return sum==temp

armstrong(1000)
for i in range(1000):
    if(armstrong(i)):
        print(i)
