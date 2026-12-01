a = float(input("Dame un lado del triangulo: "))
b = float(input("Dame otro lado del triangulo: "))
c = float(input("Dame el ultimo lado del triangulo: "))

if a <= 0 or b <= 0 or c <= 0 or a + b <= c or b + c <= a or c + a <= b:
    print("Esos lados no forman un triángulo válido")
else:
    if a == b and b == c:
        print("Es un triangulo equilatero")
    elif a == b or a == c or b == c:
        print("Es un triangulo isosceles")
    else:
        print("Es un triangulo escaleno")