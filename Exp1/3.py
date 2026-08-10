number=int(input("Enter a number: "))
divisor=0
print("Number:", number)
print("Divisor:", divisor)
if divisor==0:
    print("Division by zero is not possible.")
    print(number, "is not divisible by", divisor)
else:
    if number%divisor==0:
        print(number, "is divisible by", divisor)
    else:
        print(number, "is not divisible by", divisor)