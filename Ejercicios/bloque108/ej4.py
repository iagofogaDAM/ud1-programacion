def anadir_producto(total, contador, nombre, precio):
    nuevo_total = total + precio
    nuevo_contador = contador + 1
    print("Añadido:", nombre, "(", precio, "€). Total:", nuevo_total, "€, artículos:", nuevo_contador)
    return nuevo_total, nuevo_contador


def cerrar_ticket(total, contador)
    print("Ticket cerrado. Total:", total, "€, artículos:", contador)
    return 0, 0


total = 0
contador = 0

while True:
    opcion = input("a) Añadir producto  c) Cerrar ticket  s) Salir: ")

    if opcion == "a":
        nombre = input("Nombre del producto: ")
        precio = input("Precio: ")
        total, contador = anadir_producto(total, contador, nombre, precio)
    elif opcion == "c":
        total, contador = cerrar_ticket(total, contador)
    elif opcion == "s":
        break
    else:
        print("Opción no válida")

print("Total acumulado final:", contador)