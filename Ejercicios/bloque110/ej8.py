# Ejercicio 8. Validador de contraseña
# Pide al usuario una contraseña y compruébala con tres condiciones, mostrando el mensaje correspondiente para cada una que no se cumpla:

# Tiene al menos 8 caracteres. Si no, muestra "La contraseña debe tener al menos 8 caracteres".
# Contiene al menos un dígito: recorre la cadena con un for y comprueba si algún carácter está en "0123456789" 
# con el operador in. Si no, muestra "La contraseña debe contener al menos un dígito".
# Contiene al menos una letra mayúscula: recorre la cadena y comprueba si algún carácter está en "ABCDEFGHIJKLMNOPQRSTUVWXYZ".
# Si no, muestra "La contraseña debe contener al menos una letra mayúscula".


contraseña = input("Introduce una contraseña: ")


def cumple_longitud(comprobar):
    comprobar = len(comprobar)
    if comprobar < 8:
        print("La contraseña debe tener al menos 8 caracteres")
    else:
        return True
def tiene_digito(comprobar):
    numeros = "0123456789"
    for numero in numeros:
        if numero in comprobar:
            return True            
    else:
        print("La contraseña debe contener al menos un dígito")        
def tiene_mayus(comprobar):
    mayus = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for letra_mayus in mayus:
        if letra_mayus in contraseña:
            return True
    else:
        print("La contraseña debe contener al menos una letra mayúscula")



cumple_longitud(contraseña)
tiene_digito(contraseña)
tiene_mayus(contraseña)