for number in range(20, 9, -1):
    print("Multiplication table of", number)
    for i in range(1, 11):
        print(number, "x", i, "=", number * i)
    print()