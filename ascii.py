#To convert alphabet to ASCII code use ord()
#To convert ASCII code to Alphabet use chr()

print(ord("A"))

print(chr(65))

print("Example Program ")

for x in range(1,6):
    for y in range(x):
        print(chr(y+65), end = " ")
    print()