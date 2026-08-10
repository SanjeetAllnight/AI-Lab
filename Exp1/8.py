def areaOfRhombus(d1,d2):
    area = (d1*d2)/2
    return area
di1 = float(input("Enter first diagonal of rhombus: "))
di2 = float(input("Enter second diagonal of rhombus: "))
result = areaOfRhombus(di1,di2)
print("Area of rhombus =",result)