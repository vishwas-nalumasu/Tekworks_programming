import ecommerce_utils
dict={}
n=int(input("Enter the no.of items to add"))
for i in range(n):
    x=input("Enter the name")
    y=int(input("Enter the price"))
    dict[x]=y
r=ecommerce_utils.discount(1000)
print(r)
# ecommerce_utils.invoice(dict)
