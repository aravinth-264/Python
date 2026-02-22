num = int(input("Enter the Number:"))
count  = 0
for i in range(1,num+1):
    if(num % i == 0):
        count = count + 1
if(count == 2):
    print("Prime Number")

else:
    print("Not Prime Number")

print("-------------------------------------")
for i in range(2,101):
    count = 0
    for j in range(1,i+1):
        if(i%j == 0):
            count = count + 1
    if(count == 2):
        print(i)