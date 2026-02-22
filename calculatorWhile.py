a=int(input("Enter 1st number for calculation:"))
b=int(input("Enter 2nd number for calculation:"))
print("Choose an option\n1.Addition\n2.Difference\n3.Multiplication\n4.Division")
option = int(input("Select one option to perform:"))
while option != 5:
    match(option):
        case 1:
            print(f"{a} + {b} = {a+b}")
        case 2:
            print(f"{a} - {b} = {a-b}")
        case 3:
            print(f"{a} * {b} = {a*b}")
        case 4:
            print(f"{a} / {b} = {a/b}")
        case _:
            print("Invalid option")
            
    print("Choose an option\n1.Addition\n2.Difference\n3.Multiplication\n4.Division\n5.Exit")
    option = int(input("Select one option to perform:"))
else:
    print("----------Exit---------------")
