# Ejercicio 5. Limpieza y validación de un correo electrónico
# Pide al usuario un correo electrónico (puede tener espacios de más al principio o al final, por error de tecleo).
#  Elimina esos espacios sobrantes con strip(), conviértelo a minúsculas y comprueba,
#  con el operador in, si contiene el carácter @. Muestra el correo ya limpio si es válido, 
#  o el mensaje "Correo no válido: falta el símbolo @" si no lo contiene.

correo = input("dime tu correo")
#sin espacios delante y dentras , si solo se quiseran eliminar de los laterales hay lstrip() y rstrip()
#--- correo = correo.strip() ---
#pasamos a minusculas
# --- correo = correo.lower() ---
#para hacerlo todo junto
correo = correo.strip().lower()
if "@" in correo:
    print(correo)
else:
    print("Correo no válido: falta el símbolo @")