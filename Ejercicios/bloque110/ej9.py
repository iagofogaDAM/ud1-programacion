# Ejercicio 9. Cifrado César
# Implementa un cifrado César simple: pide al usuario una palabra (solo en minúsculas, sin espacios) y un desplazamiento (número entero). 
# A partir de esos datos, construye la palabra cifrada desplazando cada letra ese número de posiciones en el alfabeto.

# Por ejemplo, con desplazamiento 3, "abc" se convierte en "def".

# Si te pasas del final del alfabeto, vuelve a empezar por la "a". 
# Usa el operador % para conseguirlo. Por ejemplo, con desplazamiento 1, "zas" se convierte en "abt".

# Parte de alfabeto = "abcdefghijklmnopqrstuvwxyz", usa find() 
# para averiguar la posición de cada letra en el alfabeto, y ve construyendo la palabra cifrada carácter a carácter con una asignación aumentada (+=).


palabra = input("Dame tu palabra: ")
palabra = palabra.lower().strip()
desplazamiento = int(input("Dime cuantos numeros de desplazamiento quieres: "))
alfabeto = "abcdefghijklmnopqrstuvwxyz"
nueva_palabra = ""
for letra in palabra:
    nueva_letra = ((alfabeto.find(letra)+desplazamiento)%len(alfabeto))
    nueva_letra = alfabeto[nueva_letra]
    nueva_palabra += nueva_letra        
print (nueva_palabra)
