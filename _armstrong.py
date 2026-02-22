num = int(input("Enter the number:"))
ans = num
cub = 0
while(num != 0):
    rem = num % 10
    cub = rem ** 3 + cub
    num = num // 10
    
if(ans == cub):
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")