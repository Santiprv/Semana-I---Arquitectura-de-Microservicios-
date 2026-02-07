Vocales = ["a", "e", "i", "o", "u"]

while True:
    entrada = input("Ingresa una letra: ")

    if len(entrada) == 1 and entrada.isalpha():

        if entrada.lower() in Vocales:
            print(f"La letra {entrada} es una vocal")
            break

        else:
            print(f"La letra {entrada} es una consonante")
            break
    
    else:
        print("Debes ingresar obligatoriamente una letra y solo puede ser una")






    

