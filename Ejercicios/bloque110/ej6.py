# Ejercicio 6. Censura de palabras
# Pide al usuario una frase y una palabra a censurar dentro de ella. 
# Muestra cuántas palabras tiene la frase en total y, después, 
# la frase con esa palabra sustituida por tantos asteriscos como letras tenga.

frase = input("Dime una frase: ")
prohibida = input("Dime la palabra prohibida: ")

def cantidad_palabras(n):
    cantidad = len(n.split())
    return cantidad
print(f"La cantidad de palabras son: {cantidad_palabras(frase)}")
censura = (len(prohibida)*"*")
frase_final = frase.replace(prohibida, censura)
print(frase_final)




