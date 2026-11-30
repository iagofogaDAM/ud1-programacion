edad_texto = "23"
altura_texto = "1.75"
peso_texto = "70"
mayoredad_texto = "True"

#Edad de texto a numero entero
edad = int(edad_texto)
#Altura de texto a numero con decimales
altura = float(altura_texto)
#Peso de texto a numero con decimales
peso = float(peso_texto)
#Cambio de texto a bool marcando True , corrigiendose despues por el condicional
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

