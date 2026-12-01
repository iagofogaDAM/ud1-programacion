def calcular_precio_final(precio: float, cantidad: int, descuento: float = 0) -> float:
    """Calcula el precio final de una compra: precio por cantidad, menos el descuento (en %) sobre ese total."""
    total = precio * cantidad
    return total - total * descuento / 100


# Sin descuento
print(calcular_precio_final(10.5, 3))

# Con el descuento en posición
print(calcular_precio_final(20, 2, 10))

# Con el descuento como argumento con nombre
print(calcular_precio_final(15.99, 4, descuento=25))

# Con todos los argumentos con nombre
print(calcular_precio_final(precio=100, cantidad=1, descuento=50))