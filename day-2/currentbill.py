def notes(a):
    while(a>=0):
        if a>=2000:
            print("2000 rupees note:",a//2000)
            a=a%2000
        elif a>=500:
            print("500 rupees notes",a//500)
            a=a%500
        elif a>=200:
            print("200 rupees notes",a//200)
            a=a%200
        elif a>=100:
            print("100 rupees notes:",a//100)
            a=a%100
        elif a>=50:
            print("50 rupees notes:",a//50)
            a=a%50
        elif a>=20:
            print("20 rupees notes:",a//20)
            a=a%20
        elif a>=10:
            print("extra amount is",a)


notes(10)