n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))
if n1<=n2 and n1<=n3:
    smallest = n1
elif n2<=n1 and n2<=n3:
    smallest = n2
else:
    smallest = n3
print("smallest =", smallest)