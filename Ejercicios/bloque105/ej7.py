def convertir_temperatura(grados, a_fahrenheit=True):
    if a_fahrenheit:
        return grados * 9 / 5 + 32
    else:
        return (grados - 32) * 5 / 9


grados = float(input("Dame unos grados: "))

print(convertir_temperatura(grados), "°F")
print(convertir_temperatura(grados, False), "°C")
print(convertir_temperatura(grados, a_fahrenheit=False), "°C")

