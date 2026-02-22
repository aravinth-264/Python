num=int(input("Num="))
len=0
temp=num
temp1=num
while(num>0):
    num=num//10
    len+=1

ans=0
for i in range(len):
    rem=temp%10
    ans=ans+(rem**len)
    temp=temp//10
if(temp1==ans):
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")