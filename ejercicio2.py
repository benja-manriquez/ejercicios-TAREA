while True:
    cantidad_notas = int(input("¿Cuántas notas desea ingresar? "))
    if cantidad_notas <= 0:
        print("La cantidad de notas debe ser mayor a 0.")
        continue
    suma_notas = 0
    contador = 1