#set don't allow duplicate values
num = {1,2,3,1,2,3,4}
print(num)

all = {"David",True,1,96.10}
print(all)
#here True only print because True and 1 are considered as same
#here True print because True comes first
all = {"David",1,True,96.10}
print(all)
#here 1 print because 1 comes first

print(f"David is present in all:{"David" in all}")

print("------------Add element to the set---------------")
color = {"Red","Green","Black"}
print(color)
color.add("White")
print(color)

color2 = {"Indigo","Blue","Violet","Purple"}
color.update(color2)
print(color2)
print(color)

print("------------Remove element to the set---------------")
num = {1,2,3,4,5}
print(num)
num.remove(1)
print(num)
#num.remove(1)#it will show error because 1 is not present
#to avoid these kind of error use discard
num.discard(2)
print(num)
num.discard(2)
print(num)

result = num.pop()
print(result)
print(num.clear())
num2 = {1,2,3,4,5}
#res = del num2
#print(res)#error because completly delete the set

n=10/3
print("n=",n)
y=10//3
print("y=",y)

n = 6
fact = 1
while(n >= 1):
    fact = fact * n
    n = n-1
print("Factorial of 6 is ",fact)
