i=1
while(i<20):
    print(i)
    i+=1

print("--------print all numbers except 5--------------")
j=0
while j<20:
    j+=1
    if j==5:
        continue
    print(j)
print("--------print until 5--------------")
j=0
while j<20:
    j+=1
    if j==5:
        break
    print(j)