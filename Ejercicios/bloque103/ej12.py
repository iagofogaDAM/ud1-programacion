d = int(input("Dime un día"))
m = int(input("Dime un mes"))
a = int(input("Dime un año"))

bisiesto = (a % 4 == 0 and a % 100 != 0) or a % 400 == 0

if m < 1 or m > 12 :

    print ("Fecha no válida")

elif d < 1 :

    print ("Fecha no válida")

elif m == 2 and bisiesto and d > 29 :

    print ("Fecha no válida")

elif m == 2 and not bisiesto and d > 28 :

    print ("Fecha no válida")

elif m in [4, 6, 9, 11] and d > 30 :

    print ("Fecha no válida")

elif d > 31 :

    print ("'Fecha no válida")

else :

    print ("Fecha valida")


    
    




