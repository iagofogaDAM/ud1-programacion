x = "salir"
es = input("Escribe 'salir' para terminar: ")
print (es)
while True :
    if es != x:
        es = input("Escribe 'salir' para terminar: ")
        print(es)
    else :
#Si este break no esta puesto siempre se quedaria en el bucle
        break

    