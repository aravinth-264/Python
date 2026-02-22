# sum of factorial of each number which is equal to that same number.
# 145 ==> 1!+4!+5!=145
def factorial(num):
    fact=1
    i=1
    while(i<=num):
        fact=fact*i
        i+=1
    return fact
num=int(input("Num="))
temp=num
temp1=num
len=0
ans=0
while(num>0):
    num=num//10
    len+=1
for i in range(len):
    rem=temp%10
    ans=ans+factorial(rem)
    temp=temp//10
if temp1==ans:
    print("Strong Number")
else:
    print("Not a Strong Number")