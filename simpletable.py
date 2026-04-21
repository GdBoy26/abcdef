table = []

while True:
    print("\n1.Insert  2.Display  3.Search  4.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        name = input("Name: ")
        typ = input("Type: ")
        addr = input("Address: ")
        date = input("Date: ")
        table.append([name, typ, addr, date])

    elif ch == 2:
        print("\nName\tType\tAddress\tDate")
        for i in table:
            print(i[0], "\t", i[1], "\t", i[2], "\t", i[3])

    elif ch == 3:
        key = input("Enter name: ")
        found = 0
        for i in table:
            if i[0] == key:
                print("Found:", i)
                found = 1
        if not found:
            print("Not Found")

    elif ch == 4:
        break