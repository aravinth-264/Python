# square of the num and that num should be same when sum the individual number
# 9^2 = 81 ==> 8+1 = 9 
num=int(input("Num="))
sq=num**2
temp=sq
len=0
while(sq>0):
    sq=sq//10
    len+=1
ans=0
for i in range(len):
    mod=temp%10
    ans=ans+mod
    temp=temp//10
if num==ans:
    print("Neon Number")
else:
    print("Not a Neon Number")