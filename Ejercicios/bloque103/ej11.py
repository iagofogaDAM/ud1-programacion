l1 = float(input("Dame un lado del triángulo: "))
l2 = float(input("Dame otro lado del triángulo: "))
l3 = float(input("Dame el último lado del triángulo: "))

if l1 >= l2 and l1 >= l3:
    c = l1
    a = l2
    b = l3
else:
    if l2 >= l1 and l2 >= l3:
        c = l2
        a = l1
        b = l3
    else:
        c = l3
        a = l1
        b = l2

if (a * a) + (b * b) == (c * c):
    print("Es un triángulo rectángulo")
else:
    print("No es un triángulo rectángulo")