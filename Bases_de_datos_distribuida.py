def evaluacion(n):
    if n % 2 == 0:
        print("SERVIDOR A")
    else:
        print("SERVIDOR B")

id_input = int(input("Ingrese el ID: "))
n = id_input

evaluacion(n)