# # Ejercicio 2. Análisis de una frase
# Pide al usuario una frase y, sin usar bucles explícitos donde no haga falta:

# Muestra la frase invertida.
# Cuenta cuántas palabras tiene (separa la frase en una lista de palabras).
# Muestra solo las palabras de más de 4 letras, usando una comprensión de listas.
# Apóyate en slicing y en los métodos de str, que comparten filosofía con los de listas.

frase = input("Dime una frase: ")
frase_separada = frase.split()

#frase invertida
print(frase_separada[::-1])
#frase invertida por caracter
print(frase[::-1])
#cuenta palabras
print(len(frase_separada))
#muestra palabras con mas de 4 letras
print([palabra for palabra in frase_separada if len(palabra) > 4])

