def tirardado():
    import random
    n = random.randint(1, 6)
    return n
    

def tirar_dos_dados():
    return tirardado() + tirardado()

def jugar_ronda():
    dados1 = tirar_dos_dados()
    dados2 = tirar_dos_dados()
    print("Tu tirada" , dados1)
    print("Tirada de la banca" , dados2)
    if dados1 > dados2 :
        print ("Ganas tú!")
    if dados1 < dados2 :
        print("Gana la banca")
    if dados1 == dados2:
        print("Empate")

    

entrada = input("JUEGAS? : ")
if entrada == "SI" :
    jugar_ronda()
else :
    exit