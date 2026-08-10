def listOp():
    l=list(map(int,input("Enter list elements: ").split()))
    while True:
        print("\n1.Display\n2.Add\n3.Remove\n4.Sort\n5.Reverse\n6.Length\n7.Exit")
        ch=int(input("Enter choice: "))
        if ch==1:
            print(l)
        elif ch==2:
            l.append(int(input("Enter element: ")))
        elif ch==3:
            l.remove(int(input("Enter element: ")))
        elif ch==4:
            l.sort()
        elif ch==5:
            l.reverse()
        elif ch==6:
            print("Length:",len(l))
        elif ch==7:
            break
        else:
            print("Invalid")
def tupleOp():
    t=tuple(map(int,input("Enter tuple elements: ").split()))
    while True:
        print("\n1.Display\n2.Count\n3.Index\n4.Length\n5.Maximum\n6.Minimum\n7.Exit")
        ch=int(input("Enter choice: "))
        if ch==1:
            print(t)
        elif ch==2:
            print("Count:",t.count(int(input("Enter element: "))))
        elif ch==3:
            print("Index:",t.index(int(input("Enter element: "))))
        elif ch==4:
            print("Length:",len(t))
        elif ch==5:
            print("Maximum:",max(t))
        elif ch==6:
            print("Minimum:",min(t))
        elif ch==7:
            break
        else:
            print("Invalid choice")

def setOp():
    s=set(map(int,input("Enter set elements: ").split()))
    while True:
        print("\n1.Display\n2.Add\n3.Remove\n4.Length\n5.Exit")
        ch=int(input("Enter choice: "))
        if ch==1:
            print(s)
        elif ch==2:
            s.add(int(input("Enter element: ")))
        elif ch==3:
            s.remove(int(input("Enter element: ")))
        elif ch==4:
            print("Length:",len(s))
        elif ch==5:
            break
        else:
            print("Invalid")
while True:
    print("1.List")
    print("2.Tuple")
    print("3.Set")
    print("4.Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        listOp()
    elif ch == 2:
        tupleOp()
    elif ch == 3:
        setOp()
    elif ch == 4:
        break
    else:
        print("Invalid")