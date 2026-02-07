numero = int(input("Ingrese un numero: "))
divisores = 0
for i in range (1, numero):
    if numero % i == 0:
        divisores += i 
     

if divisores == numero:
    print(f" {numero} Es un numero perfecto ")

else:
    print(f"{numero} No es un numero perfecto")
        


