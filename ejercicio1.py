while True:
    try:
        nombre = input("Ingrese nombre del producto: ")
        if nombre == "":
            print("El nombre del producto no puede estar vacío.")
            continue