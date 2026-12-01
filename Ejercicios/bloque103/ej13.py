hep = float(input("Dime las horas de estancia en el parking: "))

if hep <= 1:
    print("Importe a pagar: 0 €")
else:
    importe = hep * 1.5 if hep <= 4 else 6 + (hep - 4) * 1
    print("Importe a pagar:", importe, "€")