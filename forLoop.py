colors = ["Blue","Green","Red","Black","White"]
print(type(colors))
for item in colors:
    print(item)
print("------------------------------------")
num = [1,2,3,4,5]
for item in num:
    print(item)
print("------------------------------------")
for item in num:
    print(item+2)
print("------------------------------------")
#name = {"David","Billa","Victor"}
name = ["David","Billa","Victor"]
for name in name:
    print(name)
print("------------------------------------")
for i in range(5):
    print(i)
print("------------------------------------")
for i in range(1,5): #(starting index , ending index)
    print(i)
print("------------------------------------")
for i in range(1,5,2):#(starting index , ending index,incrementation)
    print(i)
print("---------------Multiplication Table---------------------")
for i in range(1,11):
    for j in range(1,11):
        print(f"{i} * {j} = {i*j}")
print("---------------Multiplication Table for 10---------------------")
for i in range(1,11):
    a = 1
    print(f"{a} * {i} = {a*i}")
