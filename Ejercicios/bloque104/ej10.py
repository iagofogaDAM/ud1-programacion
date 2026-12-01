# Serie de Fibonacci: se muestran los n primeros términos

n = int(input("¿Cuántos términos quieres mostrar? "))

a = 0  # término actual
b = 1  # siguiente término

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()  # salto de línea final



  