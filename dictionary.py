myDict = {"name":"Aravinth" ,'rno': 96 , "City" : "Mannargudi"}
print(myDict)

print(myDict.keys())

print(myDict.values())

print(myDict.items())

for x in myDict:
    print(x)
print("----------------------------")
for x in myDict.values():
    print(x)

myDict['AvgMark']=81.2

print(myDict)

myDict.update({'Age':19})

print(myDict)