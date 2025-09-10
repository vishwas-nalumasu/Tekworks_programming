def strong(n):
    a=n
    r=0
    sum=0
    while(n>0):
        r=n%10
        sum=sum+fact(r)
        n=n//10
    if a==sum:
        print("strong number")
    else:
        print("not a strong number")

def fact(r):
    if r<=1:
        return 1
    return r*fact(r-1)

strong(1000)
