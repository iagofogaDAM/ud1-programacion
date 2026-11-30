GRAVEDAD = 9.8
ALTURA_INICIAL = 13
tiempo = float(input("Ingrese el tiempo en segundos: "))

altura = (ALTURA_INICIAL - 0.5 * GRAVEDAD * tiempo ** 2)
print("La altura del objeto después de", tiempo, "segundos es:", altura, "metros.")