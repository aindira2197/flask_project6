while True:
    a = int(input("1-son: "))
    b = int(input("2-son: "))

    print("1.Qo'shish")
    print("2.Ayirish")
    print("3.Ko'paytirish")
    print("4.Bo'lish")

    tanlov = input()

    if tanlov == "1":
        print(a + b)

    elif tanlov == "2":
        print(a - b)

    elif tanlov == "3":
        print(a * b)

    elif tanlov == "4":
        print(a / b)

    else:
        print("Xato")
