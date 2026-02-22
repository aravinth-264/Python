print("---------Union Meathod------------")
num1 = {1,2,3,4,5}
num2 = {6,7,8,9,10}
print(num1)
print(num2)
num = num1.union(num2)
print(num)
num3 = num1 | num2 # | same as union
print(num3)
print("---------Intersection Meathod------------")
num1 = {1,2,3,4,5}
num2 = {3,4,5,6,7}
num = num1.intersection(num2)
print(num)
num = num1 & num2
print(num)
num1.intersection_update(num2)
#intersection_update is used update num1 values by intersection value.
print(num1)

print("--------Difference Meathod----------")
num1 = {1,2,3,4,5}
num2 = {4,5,6,7,8}
num = num1.difference(num2)
print(num)
num = num1 - num2 #same as difference
print(num)
num1.difference_update(num2)
print(num1)
num1 -= num2 # same as num1.difference_update(num2)
print(num1)

num1 = {1,2,3,4,5}
num2 = {4,5,6,7,8}
sysdiff = num1.symmetric_difference(num2)# commom number will be eliminated
print(sysdiff)
sysdiff = num1 ^ num2 # same as num1.symmetric_difference(num2)
print(sysdiff)

print("----------Compare-------------")
col1 = {"Blue","Black","Red"}
col2 = {"White","Yellow","Green"}
print(col1.isdisjoint(col2))
col3 = {"Red","Blue","Black"}
col4 = {"Red","Blue"}
print(col3.issubset(col4))
print(col4.issubset(col3))
print(col4.issuperset(col3))
col5 = {"Black","White"}
col6 = {"Black"}
print(col5.issuperset(col6))
print(col5.issubset(col6))
