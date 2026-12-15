import archivos

# Creación de Menu sencillo

while True:
    print("Bienvenido al menú, selecciona una opción: ")
    print("1. Saludar")
    print("2. Despedirse")
    print("3. Imprimir contenido archivo \"datos.lfp\"")
    print("4. Crear archivo con saludo")

    entrada = int(input(">>"))
    
    match entrada:
        case 1:
            print("Hola")
            continue

        case 2:
            print("Adios")
            break

        case 3:
            info = archivos.leerArchivo("EntradaPractica/estudiantes.lfp")
            print(info)

        case 4:
            archivos.crearArchivo("Hola")

        case _:
            print("Selecciona una opción correcta")

    print("Con 1 digo HOLA")