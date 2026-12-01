def reintento_hasta_positivo():
    intentos = 0 
    while True:
        try:
            num = int(input("Dame un numero entero positivo: "))
        except ValueError:
            print ("El valor introducido no es un número entero. Inténtalo de nuevo.")
            intentos += 1
            continue
        if num <= 0 :
            print ("El número debe ser positivo. Inténtalo de nuevo")
            intentos += 1
            continue
        else :
            print("Tu número es : ", num)
            intentos += 1
            print("Has necesitado ",intentos,"intentos")
            break

reintento_hasta_positivo()
                          
