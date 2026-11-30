#EJERCICIO 1:
#La media hacia entre 2 y hay 3 notas
def calcular_media(nota1, nota2, nota3):
    total = nota1 + nota2 + nota3
    media = total / 3
    return media

n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

print("La media es:", calcular_media(n1, n2, n3))