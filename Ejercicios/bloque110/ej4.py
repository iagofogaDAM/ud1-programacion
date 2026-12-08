# Ejercicio 4. Detector de palíndromos
# Pide al usuario una palabra y comprueba si es un palíndromo
#  (se lee igual al derecho que al revés), como "reconocer" o "ana".
# Usa slicing con paso -1 para invertir la cadena y compárala con la original 
# (convierte ambas a minúsculas antes de comparar, para que "Ana" también cuente como palíndromo).

palabra = input("Dime un palindromo: ")

# Pasamos todo a minúsculas
palabra = palabra.lower()

# Quitamos los espacios (cambiándolos por una cadena vacía) para que
# también funcionen las frases, y solo se comparen las letras
palabra = palabra.replace(" ", "")

# Quitar tildes: para Python "á" y "a" son caracteres distintos.
# Las dos cadenas tienen las vocales en el mismo orden, así que la posición i
# nos da la pareja: con[i] es la vocal con tilde y sin[i] su versión sin tilde
sin = "aeiou"
con = "áéíóú"

for i in range(len(con)):
    palabra = palabra.replace(con[i], sin[i])

# palabra[0] da una posición, palabra[0:3] corta un trozo,
# palabra[::3] avanza sumando 3 al índice en cada paso (0, 3, 6...)
# y palabra[::-1] recorre hacia atrás, es decir, le da la vuelta
palabra_reves = palabra[::-1]

# Comparamos las dos cadenas enteras con ==
if palabra_reves == palabra:
    print("Es un palindromo")
else:
    print("No es un palíndromo")