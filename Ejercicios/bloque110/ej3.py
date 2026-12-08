# Ejercicio 3. Iniciales
# Pide al usuario su nombre completo (nombre y apellidos, separados por espacios) y 
# muestra sus iniciales en mayúsculas separadas por puntos (por ejemplo, de "ada lovelace" obtén "A.L.").

# Usa split() para separar las palabras y recorre el resultado con un for, accediendo al primer carácter de cada una.

identificador = input("Dime nombre y apellido: ")
identificador = identificador.upper()

siglas_totales = ""
for palabra in identificador.split():
    siglas_nombre = palabra[0]
    siglas_totales = siglas_totales + siglas_nombre + "."
print(siglas_totales)

   