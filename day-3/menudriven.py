list=[]
while True:

    print("1:add product")
    print("2:remove product")
    print("3:search product")
    print("4:display product")
    print("5:count product")
    print("6:sort product")
    print("7:clear product")
    print("8:exit")
    op=int(input("Enter the numbers b/w 1-8:"))
    if op==1:
        x=input("Enter the product to add:")
        list.append(x)
    elif op==2:
        x=input("Enter the product to remove:")
        for i in list:
            if x==i:
                list.remove(x)
            else:
                print("ELement not found")
    elif op==3:
        x=input("Enter the product to search:")
        if x in list:
            print("yes the product in the cart")
        else:
            print("Elment is not there")
    elif op==4:
        print(list)
    elif op==5:
        print(len(list))
    elif op==6:
        list.sort()
        print("Sort of list",list)
    elif op==7:
        list.clear()
        print("clear of list:",list)
    elif op==8:
        exit(0)