day1 = ["Alice@gmail.com", "bob@GMAIL.com", "Charlie@yahoo.com", "Alice@gmail.com"]
day2 = ["BOB@gmail.com", "david@outlook.com", "Eve@Yahoo.com", "charlie@YAHOO.com"]
day3 = ["alice@gmail.com", "eve@yahoo.com", "Frank@protonmail.com", "bob@gmail.com"]

s1=set()
for i in day1:
    s1.add(i.lower())
print(s1)

s2=set()
for i in day2:
    s2.add(i.lower())
print(s2)

s3=set()
for i in day3:
    s3.add(i.lower())
print(s3)


unqiue=s1|s2|s3
print("unqiue attendence",unqiue)

all_three=s1&s2&s3
print("who attended three days",all_three)

print("day_1",s1-(s2|s3))
print("day_2",s2-(s1|s3))
print("day_3",s3-(s1|s2))

print(s1^s2^s3)


print(s1&s2)
print(s1&s3)
print(s2&s3)




