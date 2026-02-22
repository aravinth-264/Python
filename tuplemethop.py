print("------------Tuple Meathod-------------")

num = (1,2,3,4,5,6,5,5,5,8)
print(f"Total number of 5 present in the tuple num is :{num.count(5)}")
print(f"In tuple number 3 present at the index :{num.index(3)}")
print(f"In tuple number 5 present at the index :{num.index(5)}")

print("------------Tuple Operator-------------")
student1 = ("David","John")
student2 = ("Doe","Victor")
student = student1 + student2
print(student)
multistudent = student*2
print(multistudent)