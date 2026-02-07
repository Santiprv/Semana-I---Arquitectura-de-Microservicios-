vehiculos = print("Elige un vehiculo:\nPickup: 6.0$\nGandola: 7.0$\nMudanzas: 10.0$")
opcion = input(">>> ")

match opcion:
    case "Pickup":
        distancia = int(input("Ingrese la distancia que se recorrera en kilometros: "))
        base = 6.0 
        precio = base + (distancia * 1.50)
        print(f"La tarifa es: {precio}")

    case "Gandola":
        distancia = int(input("Ingrese la distancia que se recorrera en kilometros: "))
        base = 7.0 
        precio = base + (distancia * 1.50)
        print(f"La tarifa es: {precio}")

    case "Mudanzas":
        distancia = int(input("Ingrese la distancia que se recorrera en kilometros: "))
        base = 10.0 
        precio = base + (distancia * 1.50)
        print(f"La tarifa es: {precio}")
        

        
        
