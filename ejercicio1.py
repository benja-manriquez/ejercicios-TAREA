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