a = int(input("Dame un numero entero positivo"))
b = int(input("Dame un numero entero positivo"))

def tablasmultiplicar():   
    while True:
        if a == b :
            print("Tabla del", a)
            for i in range(1,11):
                print(a,"x",i, "=", (a*i))
            break
        elif a > b:
            print("No se pueden mostrar las tablas")
            break
        else:
            for j in range (a,b+1):
                print("Tabla del", j)
                for i in range(1,11):
                    print(j,"x",i, "=", (j*i))
                if j != b:
                    print("")
           
            break

tablasmultiplicar()

