# Ejercicio 1. Gestor de tareas pendientes
# Programa un menú en bucle que gestione una lista de tareas en memoria:

# Añadir una tarea (al final de la lista).
# Marcar una tarea como completada (elimínala de la lista e imprime cuál era).
# Mostrar las tareas pendientes, numeradas.
# Salir.
# Usa los métodos de lista que necesites (append, remove, indexación...).




lista = ['lavarropa', 'lavarperro', 'lavarcoche', 'lavarcasa']

def añadir_tarea(tarea):
    lista.append(tarea)

def borrar_si_acabada(i):
    print("Completada:", lista[i])
    lista.remove(lista[i])

while True:
    n = int(input("Qué quieres hacer: 1:Añadir tarea, 2:Marcar completada, 3:Mostrar, 4:Salir "))
    if n == 1:
        tarea_nueva = input("Dime la tarea que quieres añadir: ")
        añadir_tarea(tarea_nueva)
    elif n == 2:
        print (lista)
        posicion = int(input("Posición de la tarea completada: ")) - 1
        borrar_si_acabada(posicion)
    elif n == 3:
        for numero, tarea in enumerate(lista, 1):
            print(numero, tarea)
    elif n == 4:
        break
    






