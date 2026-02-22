warmseason = ["Autumn","Summer"]
print(warmseason)

coldseason = ["Spring","winter"]
print(coldseason)

print("-------------Arithmetic Operator------------\n")
season = warmseason + coldseason
print(season)

print("-------------Membership Operator------------\n")
print("spring" in coldseason)
# in operator is used to check present or not and show true or false

print("-------------Identity Operator------------\n")
season2 = season.copy()
print(season2 is season)
#is operator is used to check identity and shows true or false