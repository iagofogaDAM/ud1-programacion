# Ejercicio 1. Contador de vocales
# Pide al usuario una palabra y cuenta cuántas vocales contiene (a, e, i, o, u, en mayúsculas o minúsculas), 
# recorriendo la cadena carácter a carácter con un for y usando el operador in para comprobar cada carácter contra la cadena "aeiouAEIOU".

mi_lista = "aeiouAEIOU"
palabra = input("Dime una palabra: ")
vocales = 0

for letra in palabra:
    if letra in mi_lista:
        vocales += 1
print(vocales)