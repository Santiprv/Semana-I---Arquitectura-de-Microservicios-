Metodos_de_pago = print("Elige un metodo de pago: \n1.Pago Movil\n2.Tarjeta")
opcion = input(">>> ")

match opcion:
    case "Pago Movil":
        while True:
            clave = str(input("Ingrese su clave de validacion: "))

            if len (clave) == 8 and clave.isdigit():
                print("Transaccion Validada")
                break
            else:
                print("La clave no puede tener menos de 8 numeros y solo puede contener numeros")

    case "Tarjeta":
        while True:
            clave = str(input("Ingrese su clave de validacion: "))

            if len (clave) == 16 and clave.isdigit():
                print("Transaccion Validada")
                break
            else:
                print("La clave no puede tener menos de 8 numeros y solo puede contener numeros")

    
