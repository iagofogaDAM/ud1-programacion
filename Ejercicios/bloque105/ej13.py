def celsius_a_fahrenheit(grados: float) -> float:
    faren = (grados * 9/5 + 32)
    return ("Los grados farenheit son: ",faren ,"Los grados centigrados son: ", grados)

print(celsius_a_fahrenheit(56.7))
print(celsius_a_fahrenheit(20))