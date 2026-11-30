nota_tareas = int(input("Dame al nota de tus tareas"))
nota_teorico = int(input("Dame al nota de tus examenes teoricos"))
nota_practico = int(input("Dame al nota de tus examenes prácticos"))


print (round(((nota_tareas * 0.15)+(nota_teorico * 0.2)+(nota_practico * 0.65)),1))