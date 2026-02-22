for x in range(1,6,1):
    for y in range(1,6,1):
        print("*",end = " ")
    print()

print("---------Left Angle Triangle------------")
for x in range(1,6):
    for y in range(x):
        print("*",end = " ")   
    print()
print("---------------------------------")
for x in range(6,1,-1):
    for y in range(x):
        print("*",end = " ")   
    print()
print("---------------------------------")
for x in range(6,1,-1):
    for y in range(x):
        print(y,end = " ")   
    print()