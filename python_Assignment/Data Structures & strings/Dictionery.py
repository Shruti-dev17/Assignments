#Assignment 5
# Creating a dictionery with students as keys and markes as values.
dict= {'John':50, 
       'Riya':80,
       'Hani':100,
       'Ram':90,
       'Ankit':44}

#asking user for input
student=input("enter student's name:")

#displaying marks if student found and "student not found" message if not found.
if student in dict: 
    print(f"{student}'s marks : {dict[student]}")
else:
    print("Student not found.")