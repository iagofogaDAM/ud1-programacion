def calcular_importe(horas):
    if horas <= 1:
        return 0
    elif horas <= 4:
        return horas * 1.5
    else:
        return 6 + (horas - 4) * 1


n = float(input("Dime el número de horas: "))
importe = calcular_importe(n)
print("Importe a pagar:", importe, "€")