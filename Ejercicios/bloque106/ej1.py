def division_controlada():
    """Divide dos números introducidos por teclado controlando errores.

    Pide al usuario dos números, los convierte con float() y muestra el
    resultado de dividir el primero entre el segundo.

    Excepciones controladas:
        ZeroDivisionError: si el segundo número es cero.
        ValueError: si alguno de los valores introducidos no es un número.
    """
    try:
        num1 = float(input("Dame el primer número: "))
        num2 = float(input("Dame el segundo número: "))
        print(num1 / num2)
    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
    except ValueError:
        print("Error: Entrada no válida, por favor introduce números.")


division_controlada()