# Ejercicio 1. Gestor de tareas pendientes
# Programa un menú en bucle que gestione una lista de tareas en memoria:

# Añadir una tarea (al final de la lista).
# Marcar una tarea como completada (elimínala de la lista e imprime cuál era).
# Mostrar las tareas pendientes, numeradas.
# Salir.
# Usa los métodos de lista que necesites (append, remove, indexación...).



tareas_descripcion  = ['lavarropa' ,'lavarperro','lavarcoche','lavarcasa']
tareas_completadas  = [False, False, False, True]


tareas = [
    [False, 'lavarropa'],
    [True, 'lavaperro']
]


for i,t in enumerate(tareas):
    print(f"{i+1} [{"X" if t[0] else " "}] {t[1]}")# -- 1 [ ] lavarropa --
    # print(t[0], t[1])

t = [False, 'lavarropa']

print("------------------------")



def añadir_tarea(tarea):
    tareas_descripcion.append(tarea)
    tareas_completadas.append(False)


# def borrar_si_acabada():
#     for i in tareas_descripcion:
#         if  == True:
#             lista.remove(i)
#             print(lista[i])

def marcar_como_completada(n):
    tareas_completadas[n-1] = True


def mostrar_lista():
    for i, t in enumerate(tareas_descripcion):
        print(f"{i+1} [{"X" if tareas_completadas[i] else " "}] {tareas_descripcion[i]}")

# añadir_tarea('lavarcan')
# borrar_si_acabada()
# print(lista)

mostrar_lista()

n = int(input("Selecciona cual quieres marcar como completada: "))
marcar_como_completada(n)

mostrar_lista()