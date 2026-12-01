def pedir_entero_positivo(mensaje):
    numero = int(input(mensaje))
    while numero <= 0:
        print("El número debe ser positivo")
        numero = int(input(mensaje))
    return numero


edad = pedir_entero_positivo("Dame tu edad: ")
dinero = pedir_entero_positivo("Dame una cantidad de dinero: ")

print("Tu edad:", edad)
print("Tu dinero:", dinero)
