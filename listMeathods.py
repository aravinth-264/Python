season = ["Summer","Winter","Autumn","Spring"]
print(season)

season.sort()
print(season)   

season.sort(reverse = True)
print(season)

mySeason = season#copy season to mySeason
season.pop()
print(season)
print(mySeason)

mySeason = season.copy() #copy season list element to mySeason
season.pop()
print(season)
print(mySeason)

num = [1,2,3,4,1,1,1,1]
num.reverse()
print(num)

num = [1,2,3,4,1,1,1,1]
print(num.count(1))
print(num.index(3))#shows 3 present at which index