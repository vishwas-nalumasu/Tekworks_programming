def prime(n):
    count = 0  
    for i in range(1, n + 1):
        for j in range(1, 2):  
            if n % i == 0:
                count += 1
    if count == 2:
        print(n, "is a prime number")
  


prime(12)
prime(7)


n = 20
print("\nPrime numbers up to", n, ":")
for i in range(2, n + 1):
    prime(i)
