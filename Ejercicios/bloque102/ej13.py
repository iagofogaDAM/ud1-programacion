edad_texto = "23"
altura_texto = "1.75"
peso_texto = "70"
mayoredad_texto = "True"
# Convertimos la edad de texto a entero porque con texto no se puede comparar (edad >= 18)
edad = int(edad_texto)
# Convertimos la altura de texto a decimal porque la necesitamos como número para calcular el IMC
altura = float(altura_texto)
# Convertimos el peso de texto a decimal porque la necesitamos como número para calcular el IMC
peso = float(peso_texto)
# Convertimos a booleano porque mayoredad es un valor True/False, no un texto
mayoredad = bool(mayoredad_texto)

if edad >= 18:
    mayoredad = True
else:
    mayoredad = False


imc = (peso) / (altura ** 2)

print("Edad:", edad)
print("Altura:", altura)
print("Es mayor:", mayoredad)
print("IMC:", imc)

