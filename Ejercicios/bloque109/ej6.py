def mostrar_progreso(actual, maximo):
   ancho = 20
   cantidadporcent = actual/maximo
   actualporcen = round(cantidadporcent * ancho)
   resto = (ancho - actualporcen)
   print(f"[{'#'*actualporcen}{'-'*resto}]")
   


mostrar_progreso(5, 20)
mostrar_progreso(65, 100)
mostrar_progreso(10, 100)