import random

def generar_numero_secreto():
    return random.randint(1, 100)

def comprobar_intento(numero_secreto, intento):
    if intento < numero_secreto:
        return "mas_bajo"
    elif intento > numero_secreto:
        return "mas_alto"
    else:
        return "acierto"

numero_secreto = generar_numero_secreto()
intentos = 0
resultado = ""

while resultado != "acierto":
    intento = int(input("Propón un número entre 1 y 100: "))
    intentos += 1
    resultado = comprobar_intento(numero_secreto, intento)

    if resultado == "mas_bajo":
        print("El número secreto es más alto")
    elif resultado == "mas_alto":
        print("El número secreto es más bajo")

print("¡Acertaste! Has necesitado", intentos, "intentos.")