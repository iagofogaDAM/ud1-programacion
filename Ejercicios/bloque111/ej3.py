
def añadir_dicc(agenda):
    nombre = input("Nombre")
    numero = input("Numero")
    if nombre not in agenda:
     agenda[nombre] = numero
    # print(agenda)

def buscar_contacto(agenda):
    nombre = input("Dime el nombre del contacto que buscas")
    contacto = agenda.get(nombre, "Contacto no encontrado")
    print(contacto)

def borrar_contacto(agenda):
    nombre = input("Dime el nombre del contacto que quieres borrar")
    del agenda[nombre]

def mostrar_orden(agenda):
for i in sorted(agenda):
    print(i, agenda[i])



def ejercicio(agenda):
    agenda = dict()
    while True:
        eleccion = int(input("1.Añadir Contacto, 2.Buscar Contacto, 3.Eliminar Contacto, 4.Ordenar y Mostrar contactos, 5.Solo Mostrar 6.Salir"))
        if eleccion == 1:       
            añadir_dicc(agenda)
        if eleccion == 2:
            buscar_contacto(agenda)
        if eleccion == 3:
            borrar_contacto(agenda)
        if eleccion == 4:
            mostrar_orden(agenda)
        if eleccion == 5:
            print(agenda)
        if eleccion == 6:
            break
       



agenda = dict()
ejercicio(agenda)

agenda = {'paco': '1996', 'lucia': '1995', 'amaia': '1993', 'zahori': '1991', 'jose luis': '1997'}
# paco = sorted(agenda)

# print(paco)

