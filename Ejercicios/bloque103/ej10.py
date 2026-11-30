pu = float(input("Dame el precio unitario: "))
ca = int(input("Dime la cantidad de artículos: "))
s = input("¿Eres socio? (s/n): ")

importe = pu * ca

if ca >= 3:
    importe = importe * 0.90
    if s == "s":
        importe = importe * 0.95
else:
    if s == "s":
        importe = importe * 0.95

print("Importe total:", importe, "€")

    