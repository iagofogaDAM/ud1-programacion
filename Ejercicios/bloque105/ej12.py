def resumen_numeros(a, b, c, d, e):
    """Recibe cinco números y devuelve el mayor, el menor y la suma de sus valores absolutos."""
    mayor = max(a, b, c, d, e)
    menor = min(a, b, c, d, e)
    suma_abs = abs(a) + abs(b) + abs(c) + abs(d) + abs(e)
    return mayor, menor, suma_abs


mayor, menor, suma_abs = resumen_numeros(4, -7, 2, -1, 9)

print("Mayor:", mayor)
print("Menor:", menor)
print("Suma de valores absolutos:", suma_abs)