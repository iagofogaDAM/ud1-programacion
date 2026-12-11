# # Ejercicio 2. Análisis de una frase
# Pide al usuario una frase y, sin usar bucles explícitos donde no haga falta:

# Muestra la frase invertida.
# Cuenta cuántas palabras tiene (separa la frase en una lista de palabras).
# Muestra solo las palabras de más de 4 letras, usando una comprensión de listas.
# Apóyate en slicing y en los métodos de str, que comparten filosofía con los de listas.

frase = "la frase es esta , enhorabuena"

frase_separada = frase.split()

frase_reves = frase_separada.sort(reverse=True)

pri
