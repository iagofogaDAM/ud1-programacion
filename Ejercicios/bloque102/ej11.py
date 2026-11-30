din1 = float(input("Que cantidad has pagado , amigo1? "))
din2 = float(input("Que cantidad has pagado , amigo2? "))
din3 = float(input("Que cantidad has pagado , amigo3? "))

total = 0
total += din1
total += din2
total += din3

media = total / 3

print("La cantidad total es: ", total)
print("La cantidad que debe pagar cada uno es: ", media)
print ("La cantidad que debe pagar amigo1 es: ", media - din1)
print ("La cantidad que debe pagar amigo2 es: ", media - din2)
print ("La cantidad que debe pagar amigo3 es: ", media - din3)   
