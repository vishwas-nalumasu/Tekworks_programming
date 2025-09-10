n=28
sum=0
a=n
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if a==sum:
    print("prefect ")
else:
    print("not prefect")