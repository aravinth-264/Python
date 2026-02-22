season = ["Spring" ,"Summer" ,"Autumn " ,"Winter" ]
print(season)
print(len(season))

all = ["Name",19,45.10,True]
print(all)

weeks = list(("Monday","Tuesday","Wednesday","Thursday","Friday","Satuday","Sunday"))
print(weeks)

print(season[0])
print(season[-1])
print(season[0:2])
print(season[0:])
print(season[:-1])
print(season[:-2])

season[2] = "Rainy"
print(season)

season2 = ["Summer","Winter"]
print(season2)
season2.append("Autumn")#add element at last 
print(season2)

season2.insert(0,"Spring")
print(season2)

num = ["1","2","3"]
season2.extend(num)
#num is added next to season2 and this is saved only in the season2 not in num.  
print(season2)
print(num)

season.remove("Winter")
print(season)
a = season.pop()# pop remove the last element
print(season)
print(a)#that removed element can be returned using pop()

season.clear()#It will clear all the elements in the list
print(season)

del season
print(season)#It shows error because it delete the season variable also.