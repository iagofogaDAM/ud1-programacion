# produ1 = input("Dime el producto:")
# precio1 = float(input("Dime su precio:"))
# produ2 = input("Dime el producto:")
# precio2 = float(input("Dime su precio:"))
# produ3 = input("Dime el producto:")
# precio3 = float(input("Dime su precio:"))
# total = (precio1+precio2+precio3)
AZUL = "\033[94m"
RESET = "\033[0m"

produ1 = "pan" 
precio1 = 1.24
produ2 = "pan leche"
precio2 = 4.44
produ3 = "pan de ad asdasda leche embutado"
precio3 = 122
total = (precio1+precio2+precio3)
print(f"{produ1:<20}{precio1:>8.2f} €")
print(f"{produ2:<20}{precio2:>8.2f} €")
print(f"{produ3:<20}{precio3:>8.2f} €")
print("-"*30)
print(f"{AZUL}Total{" ":<15}{total:>8.2f} €{RESET}")