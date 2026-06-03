while True:
    try:
        cantidad_notas = int(input("¿Cuántas notas desea ingresar? "))
        if cantidad_notas <= 0:
            print("La cantidad de notas debe ser mayor a 0.")
            continue
        suma_notas = 0
        contador = 1
        while contador <= cantidad_notas:
            try:
                nota = float(input("Ingrese nota " + str(contador) + ": "))
                if nota < 1.0 or nota > 7.0:
                    print("Por favor, ingrese una nota válida (entre 1.0 y 7.0).")
                    continue
                suma_notas = suma_notas + nota
                contador = contador + 1
            except:
                print('Error: Ingrese un número válido para la nota.')
            promedio = suma_notas / cantidad_notas
            promedio_redondeado = round(promedio, 2)
            print("\nPromedio:", promedio_redondeado)
            if promedio_redondeado >= 4.0:
                print("Estado: APROBADO")
            else:
                print("Estado: REPROBADO")
            break
    except ValueError:
        print("Error: Por favor, ingrese un número entero para la cantidad de notas.\n")