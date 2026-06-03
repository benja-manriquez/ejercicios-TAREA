saldo = 100000
while True:
    print("\n--- MENÚ CAJERO AUTOMÁTICO ---")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Girar dinero")
    print("4. Salir")
    opcion = int(input("\nSeleccione una opción: "))
    if opcion == 1:
        print("Su saldo actual es: " + str(saldo))
    elif opcion == 2:
        try:
            deposito = float(input("Monto a depositar: "))
            if deposito <= 0:
                print("Error: El monto a depositar debe ser mayor a 0.")
            else:
                saldo = saldo + deposito
                print("Depósito realizado.")
                print("Saldo actual: " + str(saldo))
        except ValueError:
            print("Error: Ingrese un monto numérico válido.")
    elif opcion == 3:
        try:
            giro = float(input("Monto a girar: "))
            if giro <= 0:
                print("Error: El monto a girar debe ser mayor a 0.")
            elif giro > saldo:
                print("Error: Fondos insuficientes. Su saldo disponible es " + str(saldo))
            else:
                saldo = saldo - giro
                print("Giro realizado con éxito.")
                print("Saldo actual: " + str(saldo))
        except ValueError:
            print("Error: Ingrese un monto numérico válido.")
    elif opcion == 4:
            print("Gracias por utilizar el cajero automático. ¡Hasta luego!")
            break        
    else:
            print("Opción no válida. Por favor, elija una opción del 1 al 4.")