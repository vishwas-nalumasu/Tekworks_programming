def grades(a):
    if a>80:
        return "DISTENSION"
    elif (a>70 and a<=80):
        return "A"
    elif (a>50 and a<=70):
        return "B"
    elif (a>40 and a<=50):
        return "C"
    else:
        return "FAIL"
    


g=int(input("Enter the avg marks of a student :"))
x=grades(g)
print(x)

