"""Calcula cuánto debe pagar cada amigo y los saldos de cada uno en un gasto compartido."""
# Pedimos lo que ha adelantado cada amigo
cant1 = float(input("Cuánto ha pagado el primero: "))
cant2 = float(input("Cuánto ha pagado el segundo: "))
cant3 = float(input("Cuánto ha pagado el tercero: "))

# Necesitamos el gasto total del viaje para poder repartirlo entre todos
total = 0
total += cant1
total += cant2
total += cant3

# Si el gasto se reparte a partes iguales, esta es la cantidad que le corresponde a cada uno
media = total / 3

# Comparamos lo que pagó cada uno con lo que le tocaba: así sabemos si puso de más (le deben) o de menos (debe)
saldo1 = cant1 - media
saldo2 = cant2 - media
saldo3 = cant3 - media

print("Gasto total:", total)
print("Cada uno debe pagar:", media)
print("Saldo del primero:", saldo1)
print("Saldo del segundo:", saldo2)
print("Saldo del tercero:", saldo3)
