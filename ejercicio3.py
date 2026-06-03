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