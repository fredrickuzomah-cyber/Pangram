import random
students={}
for i in range (3):
    name = input("Enter your name?")
    age = input("How old are you?")
    marks = input("What are your marks from your latest test?")
    subjects=["Computer science","Physical education"]
    students[name]={"name":name, "age":age, "marks":marks,"subjects":subjects}

print(students)
for i in students:
    print(i,students[i])