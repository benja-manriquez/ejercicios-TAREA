while True:
    cantidad_notas = int(input("¿Cuántas notas desea ingresar? "))
    if cantidad_notas <= 0:
        print("La cantidad de notas debe ser mayor a 0.")
        continue
    suma_notas = 0
    contador = 1
    while contador <= cantidad_notas:
        nota = float(input("Ingrese nota " + str(contador) + ": "))
        if nota < 1.0 or nota > 7.0:
            print("Por favor, ingrese una nota válida (entre 1.0 y 7.0).")
            continue
        suma_notas = suma_notas + nota
        contador = contador + 1