segundos_iniciales = int(input("Introduce el número de segundos: "))



# Conversión
horas = segundos_iniciales // 3600
segundos_restantes = segundos_iniciales - (horas * 3600)

minutos = segundos_restantes // 60
segundos_restantes = segundos_restantes - (minutos * 60)

segundos = segundos_restantes

print("horas:\t\t", horas)
print("minutos:\t", minutos)
print("segundos:\t", segundos)

print()
print(f"{horas}h{minutos}m{segundos}")