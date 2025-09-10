
students = []

for i in range(5):
    roll_no = int(input(f"Enter Roll Number of student {i+1}: "))
    name = input(f"Enter Name of student {i+1}: ")
    marks = int(input(f"Enter Marks of student {i+1}: "))
    students.append((roll_no, name, marks))


highest = students[0]
for student in students:
    if student[2] > highest[2]:  
        highest = student
print("\nStudent with highest marks:", highest[1], "with", highest[2], "marks")

print("\nStudents scoring more than 75 marks:")
found = False
for student in students:
    if student[2] > 75:
        print(student[1], "-", student[2])
        found = True

if not found:
    print("No student scored above 75 marks.")
