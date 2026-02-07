Celsius = []
Fahrenheit = []
for i in range(5):
    dato = float(input(f"Ingresa un grado Celsiu: "))
    Celsius.append(dato)

for i in Celsius:
    conversion = (i*9/5)+32
    Fahrenheit.append(conversion)


print(f"Grados Celsius {Celsius} °C")
print(f"Grados en Fahrenheit {Fahrenheit} °F")