def calcular_edad(anio_nacimiento: int, anio_actual: int) -> int:
    if not isinstance(anio_nacimiento, int) or not isinstance(anio_actual, int):
        raise TypeError
    if anio_nacimiento > anio_actual:
        raise ValueError
    return anio_actual - anio_nacimiento


anio_nacimiento = int(input("Dime tu año de nacimiento: "))
anio_actual = int(input("Dime el año actual: "))

try:
    edad = calcular_edad(anio_nacimiento, anio_actual)
    print("Tu edad es:", edad)
except TypeError:
    print("Error: Los años deben ser números enteros.")
except ValueError:
    print("Error: El año de nacimiento no puede ser posterior al año actual.")

# Segunda llamada de prueba: debe lanzar TypeError
try:
    edad = calcular_edad("1990", 2026)
    print("Tu edad es:", edad)
except TypeError:
    print("Error: Los años deben ser números enteros.")
except ValueError:
    print("Error: El año de nacimiento no puede ser posterior al añow actual.")
    

