def tabla_multiplicar(numero, i):
    resultado = numero * i
    return i, resultado


def imprimir_tabla():
    for i in range(1, 11):
        a, b = tabla_multiplicar(numero, i)
        print(f"{numero:<2}{'x':<1}{a:>3}{'=':^3}{b:>2}")


numero = int(input("Dame un numero: "))
imprimir_tabla()
