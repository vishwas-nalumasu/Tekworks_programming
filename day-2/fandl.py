def count(n):
    r=0
    sum=0
    print(n%10)
    while n>0:
        r=n%10
        n=n//10
    print(r)
    

count(123)