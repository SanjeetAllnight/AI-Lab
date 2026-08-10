import math
angleDeg=float(input("Enter angle in degrees: "))
angleRad=math.radians(angleDeg)
while True:
    print("1.Sin")
    print("2.Cos")
    print("3.Tan")
    print("4.Cosec")
    print("5.Sec")
    print("6.Cotan")
    print("7.Convert degrees to radians")
    print("8.Convert radians to degrees")
    print("9.Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        sin=math.sin(angleRad)
        print("Sin=",sin)

    elif choice==2:
        cos= math.cos(angleRad)
        print("Cos=",cos)

    elif choice==3:
        tan=math.tan(angleRad)
        print("Tan=",tan)

    elif choice==4:
        sin=math.sin(angleRad)
        if sin==0:
            print("not defined.")
        else:
            cosec=1/sin
            print("Cosec=",cosec)
    elif choice==5:
        cos=math.cos(angleRad)
        if cos==0:
            print("not defined")
        else:
            sec=1/cos
            print("Sec=",sec)
    elif choice==6:
        tan=math.tan(angleRad)
        if tan==0:
            print("not defined")
        else:
            cotan=1/tan
            print("Cotan=", cotan)
    elif choice==7:
        print(angleDeg,"degrees =",angleRad,"radians")
    elif choice==8:
        radianValue=float(input("Enter angle in radians: "))
        degreeValue=math.degrees(radianValue)
        print(radianValue,"radians =",degreeValue,"degrees")
    elif choice==9:
        print("ended.")
        break
    else:
        print("Invalid")