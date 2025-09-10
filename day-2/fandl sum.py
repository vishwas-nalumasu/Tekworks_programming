def count(n):
    r=0
    sum=0
    l=n%10
    print(l)
    while n>0:
        r=n%10
        n=n//10
    print(r)
    print(l+r)

count(123)