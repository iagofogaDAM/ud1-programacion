# Ejercicio 7. Comprobador de extensión
# Pide al usuario el nombre de un fichero y comprueba si termina en .py.
# Si no es así, muestra el mensaje "No es un fichero Python".
nombre_archivo = input("Dime el nombre del fichero y su extension")

if not nombre_archivo.endswith(".py"):
    print("No es un fichero Python")

if nombre_archivo.endswith(".py") == False:
    print("No es un fichero Python")
