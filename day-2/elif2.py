def check(a):
    if (a.isalpha()):
        print("Character")
    elif (a.isdigit()):
        print("digit")
    else:
        print("special")

c=input()
check(c)