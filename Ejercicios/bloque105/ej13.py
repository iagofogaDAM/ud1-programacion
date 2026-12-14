def celsius_a_fahrenheit(grados: float) -> float:
    faren = (grados * 9/5 + 32)
    return float(faren)

print(celsius_a_fahrenheit(56.7))
print(celsius_a_fahrenheit(20))