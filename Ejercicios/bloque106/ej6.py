import math


def raiz_cuadrada(numero: float | int) -> float:
    if not isinstance(numero, (int, float)):
        raise TypeError
    if numero < 0:
        raise ValueError
    return math.sqrt(numero)


numero = float(input("Dime un número : "))

try:
    resultado = raiz_cuadrada(numero)
    print("La raíz cuadrada es :", resultado)
except TypeError:
    print("Error: Debes introducir un número.")
except ValueError:
    print("Error: No se puede calcular la raíz cuadrada de un número negativo.")

# Segunda llamada de prueba: debe lanzar TypeError
try:
    resultado = raiz_cuadrada("16")
    print("La raíz cuadrada es :", resultado)
except TypeError:
    print("Error: Debes introducir un número.")
except ValueError:
    print("Error: No se puede calcular la raíz cuadrada de un número negativo.")
