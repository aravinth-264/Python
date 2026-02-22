msg = " Hello Everyone "
result = msg.find("Hello")
print("Position of \"Hello\" inside the msg is",result)
#position is 1 because space is present infront of hello.so that space is at the position 0.

result = msg.find("bye")
print(f"Position of \"bye\" inside the msg is\"{result}\"")
#bye is not presented in the msg.So,it print the position is -1.

result = msg.find("Hello",5,10)
#5 and 10 are index value.It find hello in that particular index only. 
print(f"Position of \"Hello\" in msg for the index of 5 to 10 is {result}")

result = msg.index("Hello")
print(f"\"Hello\" present at the index of:{result}")
# If it is not present it will not show -1 instead it will show error.
#similarly check the value in the particular index like find method.

msg = "Hello Hello"
result = msg.rindex('H')
print(f"Message after rindex('H') is {result}")
print(f"\"{msg}\"")
result = msg.strip()
print(f"Message after strip:\"{result}\"")
#It eliminate the beginning and end space.

result = msg.rstrip()
print(f"Message after rstrip:\"{result}\"")
#It eliminate the (rightside) end space.

result = msg.lstrip()
print(f"Message after lstrip:\"{result}\"")
#It eliminate the (leftside) end space.

result = msg.replace("Hello","Hi")
print(f"Message after replace:\"{result}\"")

msg2 = "Hi Hi Hi Hi Everyone"
result = msg2.replace("Hi","Hello")
print(f"Message after replace:\"{result}\"")

msg2 = "Hi Hi Hi Hi Everyone"
result = msg2.replace("Hi","Hello",1)
# 1 represent it will replace Hello for 1 occurance of Hi Instead of all.
print(f"Message after replace:\"{result}\"")

msg2 = "Hi Hi Hi Hi Everyone"
result = msg2.replace("Hi","Hello",2)
# 2 represent it will replace Hello for 2 occurance of Hi Instead of all.
print(f"Message after replace:\"{result}\"")

msg3 = "Hi,Hi,Hi,Hi,Everyone"
result = msg3.split(",")
# split wherever the , is present.
print(f"Message after split:{result}")

result = msg3.split(",",2)
# 2 means split first 2 with ,
print(f"Message after split:{result}")

msg3 = "Hi Hi Hi Hi Everyone"
result = msg3.split(" ")
# split wherever the " "(space) is present.
print(f"Message after split:{result}")
print("--------------------------------------")
msg = ['P','Y','T','H','O','N']
res = ''.join(msg)
print(res)
res = '-'.join(msg)
print(res)