# Ejercicio 1. Gestor de tareas pendientes
# Programa un menú en bucle que gestione una lista de tareas en memoria:

# Añadir una tarea (al final de la lista).
# Marcar una tarea como completada (elimínala de la lista e imprime cuál era).
# Mostrar las tareas pendientes, numeradas.
# Salir.
# Usa los métodos de lista que necesites (append, remove, indexación...).



lista  = ['lavarropa' ,'lavarperro','lavarcoche','lavarcasa']

def añadir_tarea(tarea):
    lista.append(tarea)

lista[0] = True

def borrar_si_acabada():
    for i in lista:
        if i == True:
            lista.remove(i)
            print(lista[i])


añadir_tarea('lavarcan')
borrar_si_acabada()
print(lista)



