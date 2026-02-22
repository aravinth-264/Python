print("------------For Loop---------------")
for i in range(1,11):
    row = ""
    for j in range(1,11):#1. .10
        row += str(i*j) + "\t"
        # print(i*j)
    print (row)

print("------------While Loop---------------")
a = 1
while a <=10:
    b = 1
    row = ""
    while b<=10:
        row += str(a*b) + "\t"
        b += 1
    a += 1
    print(row)