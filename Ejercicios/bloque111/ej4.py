alumnos = [
    {"nombre": "Ana", "nota": 7.5},
    {"nombre": "Luis", "nota": 4.2},
    {"nombre": "Marta", "nota": 9.0},
]

suma = 0
for alumno in alumnos:
    suma += alumno["nota"]
media = suma / len(alumnos)
print(f"Nota media: {media:.2f}")

mejor = alumnos[0]
for alumno in alumnos:
    if alumno["nota"] > mejor["nota"]:
        mejor = alumno
print(f"Nota más alta: {mejor['nombre']} ({mejor['nota']})")

aprobados = [alumno["nombre"] for alumno in alumnos if alumno["nota"] >= 5]
print(f"Aprobados: {aprobados}")