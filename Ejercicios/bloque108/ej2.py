def comprobar_digito(numero_secreto, posicion, digito_propuesto):
    divisor = 10 ** (3 - posicion)
    digito_real = (numero_secreto // divisor) % 10
    return digito_real == digito_propuesto

numero_secreto = 4271
intentos_restantes = 6
digitos_acertados = 0

while intentos_restantes > 0 and digitos_acertados < 4:
    posicion = digitos_acertados
    digito_propuesto = int(input("Dígito " + str(posicion + 1) + ": ¿cuál es? "))

    if comprobar_digito(numero_secreto, posicion, digito_propuesto):
        digitos_acertados += 1
        print("¡Correcto! Llevas", digitos_acertados, "dígitos acertados.")
    else:
        intentos_restantes -= 1
        print("Incorrecto. Te quedan", intentos_restantes, "intentos.")

if digitos_acertados == 4:
    print("¡Has ganado!")
else:
    print("Has perdido. El número secreto era " + str(numero_secreto) + ".")