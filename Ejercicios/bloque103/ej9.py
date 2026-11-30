turn1 = input("JUGADOR 1 - PIEDRA PAPEL O TIJERA! : ")
turn2 = input("JUGADOR 2 - PIEDRA PAPEL O TIJERA! : ")

if turn1 == turn2 :
    print ("Empate")
elif turn1 == "PIEDRA" and turn2 == "PAPEL":
    print ("Gana el jugador 2")
elif turn1 == "PAPEL" and turn2 == "PIEDRA":
    print ("Gana el jugador 1")
elif turn1 == "PAPEL" and turn2 == "TIJERA":
    print ("Gana el jugador 2")
elif turn1 == "PIEDRA" and turn2 == "TIJERA":
    print ("Gana el jugador 1")
elif turn1 == "TIJERA" and turn2 == "PAPEL":
    print ("Gana el jugador 1")
elif turn1 == "TIJERA" and turn2 == "PIEDRA":
        print ("Gana el jugador 2")
else : 
    print ("PERO TI ERES BURRO OU QUE!!!")