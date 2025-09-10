def largest(a,b,c):
    if(a>b):
        if(a>c):
            print("a is largest")
        else:
            print("c is largest")
    else:
        if(b>c):
            print("b is largest")
        else:
            print("c is largest")

largest(10,25,15)