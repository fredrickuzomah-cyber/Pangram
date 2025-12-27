import string
list=[]
sentence=input("Enter your sentence").lower()
for i in sentence:
    if i.isalpha():
        if not i in list:
            list.append(i)
print(list)
if len(list)==26:
    print("It's a pangram")
else:
    print("It's not a pangram")