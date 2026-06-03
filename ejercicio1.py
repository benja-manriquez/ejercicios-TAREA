while True:
    try:
        nombre = input("Ingrese nombre del producto: ")
        if nombre == "":
            print("El nombre del producto no puede estar vacío.")
            continue
        precio = float(input("Ingrese precio: "))
        descuento = float(input("Ingrese descuento (%): "))
        
        if precio < 0 or descuento < 0 or descuento > 100:
            print("Por favor, ingrese valores válidos.")
            continue
        monto_descuento = precio * (descuento / 100)
        precio_final = precio - monto_descuento
        print("\nProducto:", nombre)
        print("Precio original:", precio)
        print("Descuento:", descuento, "%")
        print("Precio final:", precio_final)
        if descuento > 50:
            print("¡ADVERTENCIA!: El descuento aplicado es mayor al 50%.")
        break
    except ValueError:
        print("Error: Por favor, ingrese solo números válidos.\n") #aqui decidi tomar un concepto que me salio en youtube, que consta de usar un solo except en ciertos casos