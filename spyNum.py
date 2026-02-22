# sum of each number and product of each number both number must be same
# 123 ==> 1+2+3 = 6 and 1*2*3 = 6
a=int(input("Enter your Number="))
l=len(str(a))
sum=0
pro=1
for i in range(l):
    rem=a%10
    sum=sum+rem
    pro=pro*rem
    a=a//10
if sum==pro:
    print("Spy Number")
else:
    print("Not a Spy Number")