variable = "adios"
print(variable)

def saludar(nombre, formal=False):
    variable = "hola"
    print(variable)
    if formal:
        return "Buenos días, " + nombre + "."
    else:
        return "¡Hola, " + nombre + "!"


print(saludar("paco", True))
print(saludar("paco"))
print(variable)