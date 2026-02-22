print("------------------Left Angle---------------------------")
num=int(input("Num="))
for i in range(1,num+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("==============================================================")
print("--------------Left Angle with Number--------------------")
for i in range(1,num+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print("==============================================================")
print("--------------Left Right Angle with Seq Number--------------------")
count=0
for i in range(1,num+1):
    for j in range(1,i+1):
        count=count+1
        print(count,end=" ")
    print()
print("==============================================================")
print("--------------Left Right Angle with order Number---------------")
count=0
for i in range(1,num+1):
    count=count+1
    for j in range(1,i+1):
        print(count,end=" ")
    print()
print("==============================================================")
print("------------------Right Angle---------------------------")
for i in range(1,num+1):
    for j in range(num-i,0,-1):
        print(" ",end=" ")
    for k in range(1,i+1):
        print("*",end=" ")
    print()
print("==============================================================")
print("--------------Right Angle with Number--------------------")
for i in range(1,num+1):
    for j in range(num-i,0,-1):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()
print("==============================================================")
print("--------------Triangle--------------------")
for i in range(1,num+1):
    for j in range(num-i,0,-1):
        print(" ",end=" ")
    for k in range(1,(i+1)+(i-1)):
        print("*",end=" ")
    print()
print("==============================================================")
for i in range(1,num+1):
    for j in range(num-(i-1),0,-1):
        print("*",end=" ")
    print()
print("==============================================================")
for i in range(1,num+1):
    for j in range(i-1,0,-1):
        print(" ",end=" ")
    for k in range(num-(2*(i-1)),0,-1):
        print("*",end=" ")
    print()