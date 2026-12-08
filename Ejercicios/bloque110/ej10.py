# Ejercicio 10. Letra del DNI
# Pide al usuario los 8 dígitos numéricos de un DNI (como un único número entero) y 
# calcula su letra correspondiente aplicando el algoritmo oficial: calcula el resto de dividir el número entre 23 y
# usa ese resto como índice para buscar la letra correspondiente dentro de la cadena "TRWAGMYFPDXBNJZSQVHLCKE". 
# Muestra el DNI completo (número + letra) con un f-string.




numeros_dni = int(input("Dime los numeros de tu dni: "))

resto = (numeros_dni%23)

cadena = "TRWAGMYFPDXBNJZSQVHLCKE"
letra = cadena[resto]


print(f"{numeros_dni}{letra}")